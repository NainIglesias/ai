"""Un sustituto del modelo hecho de reglas por palabras clave: lee un ticket sin ningún modelo de lenguaje.

Responde al instante, siempre igual y siempre con campos válidos, de modo que el código que construye su modelo
con make_model("rules") (run_reader.py, los tests) puede ejecutarse sin modelo; las celdas que llaman al servidor
directamente siguen necesitando uno. Es también una línea base: un modelo de lenguaje tiene que leer los tickets
mejor que estas pocas líneas para que compense su coste.
"""

import json
import re

from helpdesk.llm import FunctionModel
from helpdesk.generate_tickets import FABRIC_ITEMS, GARMENTS, ITEMS, WEARABLES

# Sacadas de las palabras de las definiciones de categoría (helpdesk.tickets.CATEGORIES), como las escribiría alguien
# antes de leer ningún ticket. Se comprueban en este orden: gana la primera categoría con una palabra clave en el ticket.
CATEGORY_KEYWORDS = [
    ("returns", ["send back", "return", "exchange", "don't fit", "damaged", "faulty", "wrong", "repair", "warranty"]),
    ("billing", ["pay", "charge", "invoice", "discount", "code", "gift card", "refund"]),
    ("account", ["log in", "login", "password", "email address", "marketing", "delete", "account", "personal data"]),
    ("shipping", ["where is", "delivery", "delivered", "tracking", "late", "lost", "parcel", "cancel", "ship"]),
    ("product", ["size", "material", "how to use", "care", "clean", "stock"]),
]
ORDER_NUMBER = re.compile(r"(?<!\d)\d{5}(?!\d)")
PRODUCTS = sorted(set(WEARABLES + GARMENTS + FABRIC_ITEMS + ITEMS), key=len, reverse=True)


def ticket_text(messages: list[dict]) -> str:
    return messages[-1]["content"].removeprefix("<ticket>\n").removesuffix("\n</ticket>")


def rules_category(text: str) -> str:
    lowered = text.lower()
    for category, keywords in CATEGORY_KEYWORDS:
        if any(keyword in lowered for keyword in keywords):
            return category
    return "other"


def rules_request(text: str) -> str:
    """La primera pregunta del ticket, o su primera frase; las reglas no saben resumir ni traducir."""
    sentences = re.findall(r"[^.!?\n]+[.!?]?", text)
    questions = [sentence.strip() for sentence in sentences if sentence.strip().endswith("?")]
    request = questions[0] if questions else max(sentences, key=len, default=text).strip()
    return request[:150] if len(request) >= 3 else "No request"


def rules_reply(messages: list[dict]) -> str:
    text = ticket_text(messages)
    number = ORDER_NUMBER.search(text)
    fields = {
        "category": rules_category(text),
        "order_number": f"ORD-{number.group()}" if number else None,
        "products": [product for product in PRODUCTS if product.lower() in text.lower()][:5],
        "request": rules_request(text),
    }
    return json.dumps(fields)


def rules_model() -> FunctionModel:
    return FunctionModel(rules_reply, name="keyword-rules")
