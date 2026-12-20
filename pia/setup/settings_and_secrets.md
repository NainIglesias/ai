# Ajustes y secretos

Un programa suele necesitar valores que no forman parte de su código: la dirección de un servidor, el nombre de un modelo, una contraseña, una clave de API. Cambian de un ordenador a otro mientras el código sigue igual, y un secreto no debe estar nunca en el código, porque el código se comparte, se copia y se sube a Git. Los programas los leen de **variables de entorno** y, durante el desarrollo, normalmente de un fichero llamado `.env`.

## Variables de entorno

Todo programa en ejecución, un **proceso**, tiene un conjunto de valores de texto con nombre: su entorno. Un proceso recibe una copia del entorno del que lo ha lanzado: un terminal pasa su entorno a los comandos que ejecutas en él, y un editor a los programas que arranca. Un cambio que hace un proceso afecta solo a él y a los procesos que lance después, nunca al que lo lanzó.

Definir una variable para un terminal y leerla de nuevo:

```bash
# Linux y macOS (bash, zsh)
export LLM_MODEL=qwen3.5:2b
echo $LLM_MODEL
```

```powershell
# Windows (PowerShell)
$env:LLM_MODEL = "qwen3.5:2b"
$env:LLM_MODEL
```

La variable dura hasta que se cierra ese terminal, y solo la ven los programas lanzados desde él. En bash, una variable también se puede dar a un solo comando: `LLM_MODEL=gemma3:1b python script.py`.

Python lee el entorno a través de `os.environ`, un diccionario de textos:

```python
import os

model = os.environ.get("LLM_MODEL", "qwen3.5:2b")   # un valor por defecto cuando no está definida
api_key = os.environ["LLM_API_KEY"]                 # KeyError si no está definida: para ajustes sin un valor por defecto razonable
timeout = int(os.environ.get("LLM_TIMEOUT_SECONDS", "120"))   # todo valor es un texto: conviértelo
```

Un kernel de Jupyter también es un proceso: recibe el entorno del editor que lo arrancó, tal como estaba cuando el editor se inició. Una variable exportada más tarde en un terminal no llega hasta él, y reiniciar el kernel tampoco lo cambia. Es una de las razones por las que un fichero de ajustes resulta más cómodo durante el desarrollo.

## Ficheros `.env`

Un fichero `.env` contiene un ajuste por línea, y las líneas que empiezan por `#` son comentarios:

```text
# El modelo al que llaman los notebooks
LLM_MODEL=qwen3.5:2b
LLM_API_KEY=tu-clave
```

La biblioteca `python-dotenv` copia estos ajustes en `os.environ`, de modo que el resto del programa los lee como variables de entorno:

```python
from dotenv import find_dotenv, load_dotenv

load_dotenv()
find_dotenv() or "no .env found"
```

`load_dotenv()` busca un fichero que se llame exactamente `.env`: en un script, en la carpeta del script y después en cada carpeta superior; en un notebook, lo mismo a partir de la carpeta de trabajo del kernel, que los editores fijan en la del propio notebook. `find_dotenv()` devuelve la ruta del fichero que encuentra, y un texto vacío si no hay ninguno. Un fichero que no se lee suele tener mal el nombre (`env`, o `.env.txt` en un Windows que oculta las extensiones) o estar en otra carpeta.

Dos comportamientos explican la mayoría de las sorpresas:

- **Gana el entorno.** `load_dotenv()` no cambia una variable que ya está definida. Una variable exportada en el terminal, o definida por un `load_dotenv()` anterior en el mismo proceso, oculta el valor escrito en el fichero.
- **Un cambio en `.env` necesita un reinicio.** En un notebook, volver a ejecutar `load_dotenv()` no sustituye los valores que fijó la primera ejecución: reinicia el kernel, para que el nuevo proceso lea el fichero desde cero.

## Mantener los secretos fuera de Git

`.env` figura en el `.gitignore` del repositorio, de modo que Git nunca lo registra. Lo que el repositorio registra en su lugar es un ejemplo, a menudo `.env.example`, con todos los ajustes que lee el programa, un comentario en cada uno y marcadores de posición en vez de secretos. Quien clona el repositorio lo copia a `.env` y lo rellena.

Una clave que llega a un commit, aunque sea durante un minuto, deja de ser secreta: revócala en el proveedor y crea una nueva. Borrarla en un commit posterior no basta, porque el historial la conserva, y también cada clon y cada fork.

## En programas más grandes

Un programa con muchos ajustes los lee en un solo lugar, los comprueba y los convierte al arrancar, de modo que un valor ausente o erróneo lo detiene de inmediato con un mensaje claro, en vez de fallar más tarde en mitad de una tarea. La biblioteca `pydantic-settings` lo hace con una clase cuyos campos son los ajustes: lee cada uno de una variable de entorno o de `.env`, y lo valida y lo convierte como hace Pydantic con cualquier modelo:

```python
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="LLM_", env_file=".env", extra="ignore")

    base_url: str = "http://localhost:11434/v1"
    model: str = "qwen3.5:2b"
    api_key: SecretStr
    timeout_seconds: float = Field(default=120, gt=0)


settings = Settings()
```

- Cada campo se lee de la variable que lleva su nombre con el prefijo, en mayúsculas o no: `model` de `LLM_MODEL`, `api_key` de `LLM_API_KEY`. El prefijo separa las variables del programa de las de otros programas del mismo entorno.
- Un campo con valor por defecto es opcional. Uno sin él, aquí `api_key`, es obligatorio: cuando no está definido, `Settings()` lanza un `ValidationError` que lo nombra.
- Todo valor llega como texto y se convierte al tipo del campo: `LLM_TIMEOUT_SECONDS=30` pasa a ser el número 30,0, mientras que `LLM_TIMEOUT_SECONDS=soon`, o `0`, que `gt=0` rechaza, detiene el programa en `Settings()`, con un mensaje que nombra el ajuste y el valor.
- `SecretStr` mantiene la clave fuera de lo que se imprime o se registra: imprimirla, o imprimir todo `settings`, muestra `**********`, y `settings.api_key.get_secret_value()` devuelve el texto, allí donde el cliente lo necesita.
- El orden es el de `load_dotenv`: una variable de entorno gana a `.env`, y `.env` al valor por defecto. Los valores pasados a la clase, como en `Settings(model="gemma3:1b")`, ganan a todos ellos, que es como un test fija los valores que necesita. `extra="ignore"` permite que `.env` contenga ajustes que lean otras partes del programa.
- `env_file=".env"` es relativo a la carpeta desde la que se ejecuta el programa. Un programa que puede arrancarse desde cualquier sitio lo ancla a su propia carpeta, con `Path(__file__).parent / ".env"`.

El resto del programa recibe `settings`, o los objetos construidos a partir de él, y nunca lee el entorno por sí mismo: un cambio de modelo, de servidor o de clave es un cambio de ajustes, no de código. El ejemplo resuelto [ai-chat-guardrails](https://github.com/avidaldo/ai-chat-guardrails) lee sus ajustes así, en `chatbot/config.py`.

Los contenedores y las plataformas de alojamiento entregan los ajustes a un programa de la misma forma, como variables de entorno: `docker run --env-file .env image` pasa a un contenedor los ajustes de un fichero `.env`, y la página de secretos de una plataforma los pasa uno a uno como variables. Un programa que lee sus ajustes del entorno se ejecuta sin cambios en un portátil, en un contenedor y en un servidor.

## Referencias

- [python-dotenv](https://github.com/theskumar/python-dotenv)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) y [los tipos secretos](https://docs.pydantic.dev/latest/api/types/#pydantic.types.SecretStr)
- *The Twelve-Factor App*: [guardar la configuración en el entorno](https://12factor.net/config)
