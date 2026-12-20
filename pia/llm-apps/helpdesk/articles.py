"""El centro de ayuda de la tienda: un fichero Markdown por artículo, en helpdesk/articles/."""

from pathlib import Path

import pandas as pd

ARTICLES_DIR = Path(__file__).resolve().parent / "articles"


def load_articles() -> pd.DataFrame:
    """Una fila por artículo: su id (el nombre del fichero), su título (la primera línea) y su texto."""
    rows = []
    for path in sorted(ARTICLES_DIR.glob("*.md")):
        title_line, body = path.read_text(encoding="utf-8").split("\n", 1)
        rows.append({"id": path.stem, "title": title_line.removeprefix("# ").strip(), "text": body.strip()})
    return pd.DataFrame(rows)
