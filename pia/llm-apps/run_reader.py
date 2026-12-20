"""Ejecuta el lector sobre los tickets etiquetados y guarda la ejecución en results/.

    python run_reader.py --name qwen3.5-2b
    python run_reader.py --name keyword-rules --model rules
    python run_reader.py --name qwen3.5-2b-thinking --thinking --default-sampling --max-tokens 4000

Por defecto el modelo es qwen3.5:2b en Ollama, en este ordenador. Otro servidor recibe su dirección y su modelo, y la
clave de la variable de entorno LLM_API_KEY, para que nunca aparezca en el comando:

    python run_reader.py --name gemini --base-url https://generativelanguage.googleapis.com/v1beta/openai \\
        --model gemini-3.5-flash-lite --reasoning-effort minimal

Una ejecución en la CPU de un portátil tarda minutos; una que razona, mucho más.
"""

import argparse
import os

from helpdesk.evaluation import run_reader, save_run
from helpdesk.llm import LOCAL_SERVER, make_model
from helpdesk.tickets import load_tickets


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--name", required=True, help="a name for the run, used in the file name")
    parser.add_argument("--model", default="qwen3.5:2b", help='the model\'s name, or "rules" for the keyword rules')
    parser.add_argument("--base-url", default=LOCAL_SERVER, help="the address of a chat-completions server")
    parser.add_argument("--reasoning-effort", default="none", help="the lowest thinking level the model accepts")
    parser.add_argument("--thinking", action="store_true",
                        help="send no reasoning effort, so that a model that thinks by default does")
    parser.add_argument("--default-sampling", action="store_true",
                        help="send no temperature, so that the server applies its sampling settings for the model")
    parser.add_argument("--max-tokens", type=int, default=300, help="the most tokens each answer may use")
    arguments = parser.parse_args()

    model = make_model(arguments.model, arguments.base_url, os.environ.get("LLM_API_KEY", "not-needed"),
                       reasoning_effort=None if arguments.thinking else arguments.reasoning_effort,
                       temperature=None if arguments.default_sampling else 0)
    run = run_reader(model, load_tickets(), max_tokens=arguments.max_tokens)
    path = save_run(run, arguments.name)
    print(f"{len(run)} tickets, {(run['status'] == 'ok').sum()} read, saved in {path}")


if __name__ == "__main__":
    main()
