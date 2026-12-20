"""Hablar con un modelo de lenguaje: cualquier servidor que use el protocolo de chat completions, o un sustituto.

Ollama, el servidor de llama.cpp, LM Studio y vLLM sirven modelos autoalojados con este protocolo, y muchos
proveedores también lo ofrecen, así que un solo cliente sirve para ambos. make_model elige el modelo en un solo lugar,
a partir de argumentos simples; un programa que los lee de su entorno lo hace como muestra la nota de configuración
*Ajustes y secretos*.
"""

import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

import openai


class ModelUnavailable(Exception):
    """El modelo no respondió: el servidor está caído, es demasiado lento, está sobrecargado o se ha agotado la cuota."""


@dataclass
class ChatReply:
    content: str
    finish_reason: str
    input_tokens: int
    output_tokens: int
    seconds: float
    model: str


class ChatModel(Protocol):
    """Lo que el resto del código necesita de un modelo: mensajes de entrada, una respuesta de salida."""

    name: str

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply: ...


class OpenAICompatibleModel:
    """Un modelo detrás de un endpoint de chat completions, autoalojado o en un proveedor."""

    def __init__(self, base_url: str, model: str, api_key: str = "not-needed", reasoning_effort: str | None = None,
                 temperature: float | None = 0, timeout_seconds: float = 120):
        self.name = model
        self.reasoning_effort = reasoning_effort
        self.temperature = temperature
        self.client = openai.OpenAI(base_url=base_url, api_key=api_key, timeout=timeout_seconds)

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        options: dict = {"max_tokens": max_tokens}
        # Cada ajuste se envía solo cuando tiene un valor, para que en otro caso se aplique el valor por defecto del servidor.
        if self.temperature is not None:
            options["temperature"] = self.temperature
        if self.reasoning_effort:
            options["reasoning_effort"] = self.reasoning_effort
        if schema is not None:
            options["response_format"] = {
                "type": "json_schema", "json_schema": {"name": "answer", "schema": schema, "strict": True},
            }
        start = time.perf_counter()
        try:
            response = self.client.chat.completions.create(model=self.name, messages=messages, **options)
        except (openai.APIConnectionError, openai.RateLimitError, openai.InternalServerError) as error:
            # El cliente ya los ha reintentado dos veces. Un nombre de modelo o una clave incorrectos lanzan otros errores,
            # que no son caídas del servicio: son fallos que hay que corregir, así que aquí no se capturan.
            raise ModelUnavailable(f"{type(error).__name__}: {error}") from error
        choice = response.choices[0]
        return ChatReply(
            content=choice.message.content or "",
            finish_reason=choice.finish_reason,
            input_tokens=response.usage.prompt_tokens if response.usage else 0,
            output_tokens=response.usage.completion_tokens if response.usage else 0,
            seconds=time.perf_counter() - start,
            model=response.model,
        )


class ScriptedModel:
    """Un sustituto de un modelo en los tests: devuelve respuestas preparadas en orden y recuerda lo que se le envió.

    Una respuesta que sea una excepción se lanza en vez de devolverse, para imitar a un modelo que no responde.
    """

    def __init__(self, replies: list[str | Exception], name: str = "scripted"):
        self.name = name
        self.replies = list(replies)
        self.calls: list[list[dict]] = []

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        self.calls.append(messages)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return ChatReply(content=reply, finish_reason="stop", input_tokens=0, output_tokens=0, seconds=0.0,
                         model=self.name)


class FunctionModel:
    """Un sustituto cuya respuesta calcula una función a partir de los mensajes: instantáneo, gratuito y repetible."""

    def __init__(self, respond: Callable[[list[dict]], str], name: str):
        self.name = name
        self.respond = respond

    def complete(self, messages: list[dict], schema: dict | None = None, max_tokens: int = 300) -> ChatReply:
        start = time.perf_counter()
        content = self.respond(messages)
        return ChatReply(content=content, finish_reason="stop", input_tokens=0, output_tokens=0,
                         seconds=time.perf_counter() - start, model=self.name)


LOCAL_SERVER = "http://localhost:11434/v1"


def make_model(model: str = "qwen3.5:2b", base_url: str = LOCAL_SERVER, api_key: str = "not-needed",
               reasoning_effort: str | None = "none", temperature: float | None = 0,
               timeout_seconds: float = 120) -> ChatModel:
    """El modelo que se usa, elegido en un solo lugar.

    "rules" da las reglas por palabras clave de helpdesk.rules, que no necesitan modelo. Cualquier otro nombre es un
    modelo detrás de un endpoint de chat completions, por defecto Ollama en este ordenador, sin razonamiento y con
    temperatura 0. None en reasoning_effort o en temperature no envía nada, para que se aplique el valor por defecto
    del servidor para ese modelo.
    """
    if model == "rules":
        from helpdesk.rules import rules_model
        return rules_model()
    return OpenAICompatibleModel(base_url, model, api_key, reasoning_effort, temperature, timeout_seconds)
