"""Medir el lector sobre los tickets etiquetados: una ejecución guardada por fichero y los números calculados a partir de los ficheros.

Guardar cada ejecución permite recalcular, comprobar y comparar los números más adelante sin volver a llamar a un modelo.
"""

import json
import re
from datetime import date
from pathlib import Path

import pandas as pd

from helpdesk.llm import ChatModel
from helpdesk.reader import read_ticket

RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"


def run_reader(model: ChatModel, tickets: pd.DataFrame, retries: int = 1, max_tokens: int = 300) -> pd.DataFrame:
    """Una fila por ticket: lo que devolvió el lector, cuánto tardó y cuántos tokens usó."""
    rows = []
    for ticket in tickets.itertuples():
        result = read_ticket(model, ticket.text, retries=retries, max_tokens=max_tokens)
        fields = result.fields
        rows.append({
            "id": ticket.id,
            "model": model.name,
            "status": result.status,
            "first_attempt_valid": result.first_attempt_valid,
            "attempts": result.attempts,
            "category": fields.category if fields else None,
            "order_number": fields.order_number if fields else None,
            "products": fields.products if fields else None,
            "request": fields.request if fields else None,
            "input_tokens": result.input_tokens,
            "output_tokens": result.output_tokens,
            "seconds": round(result.seconds, 3),
            "errors": result.errors,
        })
    return pd.DataFrame(rows)


def save_run(run: pd.DataFrame, name: str) -> Path:
    """Escribe la ejecución en results/<name>-<date>.jsonl, un ticket por línea."""
    RESULTS_DIR.mkdir(exist_ok=True)
    # Los nombres de modelo pueden contener ":" o "/", que los nombres de fichero de algunos sistemas no admiten.
    safe_name = re.sub(r"[^A-Za-z0-9._-]+", "-", name)
    path = RESULTS_DIR / f"{safe_name}-{date.today().isoformat()}.jsonl"
    # pandas guarda un texto ausente como NaN, que JSON no tiene: se escribe como null.
    records = run.astype(object).where(run.notna(), None).to_dict(orient="records")
    with open(path, "w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")
    return path


def load_run(path: Path) -> pd.DataFrame:
    return pd.read_json(path, lines=True, dtype={"order_number": "str", "category": "str"})


def compare(run: pd.DataFrame, tickets: pd.DataFrame) -> pd.DataFrame:
    """La ejecución junto a las etiquetas, una fila por ticket, con una columna por comprobación."""
    merged = run.merge(tickets[["id", "text", "category", "order_number"]], on="id", suffixes=("", "_label"))
    merged["category_right"] = merged["category"] == merged["category_label"]
    # Un número de pedido ausente es NaN en ambas columnas, y NaN nunca es igual a NaN: se compara con un marcador. Un
    # ticket que el lector no pudo leer no tiene ningún campo, lo cual nunca es correcto, aunque la etiqueta no tenga número.
    answered = merged["status"] == "ok"
    merged["order_number_right"] = answered & (
        merged["order_number"].fillna("none") == merged["order_number_label"].fillna("none"))
    return merged


def summarise(run: pd.DataFrame, tickets: pd.DataFrame) -> dict:
    """Los números del lector en una ejecución."""
    merged = compare(run, tickets)
    # float() e int(): números simples de Python, que se muestran como números y no como np.float64(...) de NumPy.
    return {
        "model": run["model"].iloc[0],
        "tickets": len(merged),
        "invalid at first attempt": round(1 - float(merged["first_attempt_valid"].mean()), 3),
        "needs review": int((merged["status"] == "needs_review").sum()),
        "model unavailable": int((merged["status"] == "model_unavailable").sum()),
        "category accuracy": round(float(merged["category_right"].mean()), 3),
        "order number accuracy": round(float(merged["order_number_right"].mean()), 3),
        "seconds per ticket (median)": round(float(merged["seconds"].median()), 2),
        "seconds per ticket (95th percentile)": round(float(merged["seconds"].quantile(0.95)), 2),
        "input tokens per ticket": int(round(merged["input_tokens"].mean())),
        "output tokens per ticket": int(round(merged["output_tokens"].mean())),
    }


def confusion(run: pd.DataFrame, tickets: pd.DataFrame) -> pd.DataFrame:
    """Filas: la etiqueta; columnas: lo que dijo el lector. La diagonal contiene los acuerdos."""
    merged = compare(run, tickets)
    return pd.crosstab(merged["category_label"], merged["category"].fillna("(no answer)"),
                       rownames=["label"], colnames=["reader"])
