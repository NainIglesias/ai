"""La bandeja de soporte de una pequeña tienda en línea de material de exterior: 60 tickets sintéticos, con etiquetas.

Los tickets están en tickets.jsonl, un objeto JSON por línea. Son inventados: generate_tickets.py los escribió
a partir de plantillas hechas a mano, con saludos, despedidas, texto en minúsculas y algún error tipográfico añadido.

Cada ticket tiene tres etiquetas, escritas como las escribiría una persona que etiquetase la bandeja:

- category: una de CATEGORIES, siguiendo BORDERLINE_RULES;
- order_number: el pedido que menciona el ticket, como ORD- y cinco dígitos, o None;
- articles: los artículos del centro de ayuda (helpdesk/articles/) que lo responden; vacío si ninguno lo hace.

Como todos los datos etiquetados, las etiquetas contienen errores: unos pocos tickets llevan una categoría que las
definiciones no respaldan. planted_label_errors() dice cuáles, cuando ya los hayas buscado tú.
"""

import json
from pathlib import Path

import pandas as pd

HELPDESK_DIR = Path(__file__).resolve().parent
TICKETS_PATH = HELPDESK_DIR / "tickets.jsonl"
PLANTED_LABEL_ERRORS_PATH = HELPDESK_DIR / "planted_label_errors.jsonl"

CATEGORIES = {
    "shipping": "where an order is, delivery times, tracking, late, lost or misdelivered parcels, "
                "and changing or cancelling an order before it ships",
    "returns": "sending back or exchanging an item the customer has received, including items that don't fit "
               "or arrived damaged, faulty or wrong, and repairs under warranty",
    "billing": "payments, charges, invoices, discount codes, gift cards, and refunds that have not arrived",
    "product": "questions about a product when nothing is wrong with an order: which size to choose, materials, "
               "how to use or care for it, stock",
    "account": "logging in, passwords, the email address of the account, marketing emails, "
               "and deleting the account or personal data",
    "other": "anything else: compliments, job applications, offers from other companies, spam, "
             "or messages with no clear request",
}

BORDERLINE_RULES = [
    "A refund that has not arrived for an item already sent back is billing, not returns.",
    "An item that arrived damaged, faulty or wrong is returns, even if the customer asks for their money back.",
    "When a ticket contains several requests, the category is the one of the first request.",
]


def _read_jsonl(path: Path) -> pd.DataFrame:
    return pd.DataFrame([json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()])


def load_tickets() -> pd.DataFrame:
    """Una fila por ticket: id, text y las tres etiquetas (category, order_number, articles)."""
    return _read_jsonl(TICKETS_PATH)


def planted_label_errors() -> pd.DataFrame:
    """Los tickets cuya etiqueta de categoría contradice las definiciones: id, label y correct_category."""
    return _read_jsonl(PLANTED_LABEL_ERRORS_PATH)
