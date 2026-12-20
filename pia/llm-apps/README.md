# Construir con modelos de lenguaje

Cómo usar un modelo de lenguaje desde tus propios programas: llamarlo en tu ordenador o a través de una API, cuánto cuesta una llamada, qué la limita y qué ajustes cambian su respuesta, qué necesita un modelo para ejecutarse en tu propio hardware, escribir sus instrucciones, obtener respuestas que tu código pueda comprobar, probar sin un modelo, medir si funciona y encontrar el texto que necesita. El ejemplo que vertebra el curso es la bandeja de soporte de una pequeña tienda en línea de material de exterior, cuyos tickets inventados y centro de ayuda están en `helpdesk/`.

## Itinerario

### Usar un modelo

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ básico | [Llamar a un modelo de lenguaje](calling_a_model.ipynb) | Un modelo detrás de una API: servidor y cliente; el modelo de un proveedor, su clave de API y la biblioteca propia de Google; un servidor en tu ordenador, Ollama, y por qué, con su propia biblioteca; el cliente propio de OpenAI y su API Responses; las *chat completions*, la petición que aceptan muchos servidores, a mano y con el paquete `openai`; qué vía usar; los errores que puede lanzar una llamada |
| 2 | ★ básico | [Tokens, tiempo y coste](tokens_and_cost.ipynb) | Tokens y tokenizadores; los tokens de una llamada; la caché de prompts; el tiempo de una respuesta; el coste de una llamada; elegir un modelo; contar tokens antes de una llamada |
| 3 | ★ básico | [Conversaciones y la ventana de contexto](conversations_and_context.ipynb) | Roles; sin memoria entre llamadas; cómo crece una conversación; la ventana de contexto y qué hace el servidor cuando un chat la desborda; por qué un contexto largo no es gratis |
| | profundización | [Cuando el servidor guarda la conversación](complementary/conversations_on_the_server.ipynb) | La API Interactions de Google y la API Responses de OpenAI, que pueden guardar una conversación en los servidores del proveedor; por qué el modelo sigue leyendo, y el proveedor sigue cobrando, todo el texto; qué almacena el servidor, cómo borrarlo y `store=False`; la API Responses parcial de Ollama, que ignora una conversación almacenada sin dar error; quién debería guardar la conversación |
| 4 | ★ básico | [Ajustes de la respuesta](answer_settings.ipynb) | Temperatura; la longitud de la respuesta; el razonamiento (*thinking*) |
| 5 | estándar | [Ejecutar modelos de pesos abiertos](running_open_weight_models.ipynb) | Qué es un modelo descargado: parámetros, cuantización, licencia; la memoria de los pesos y del contexto; tarjeta gráfica o procesador; otros servidores locales; dónde ejecutar un modelo y cuándo compensa ejecutarlo tú mismo |

### Un componente que usa un modelo: el lector de tickets

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 6 | ★ básico | [Escribir prompts](writing_prompts.ipynb) | Decir lo que quieres; definiciones y reglas para los casos límite en el mensaje de sistema; delimitadores contra la inyección de prompts; ejemplos en el prompt; prompts como código; probar los prompts con otros ejemplos distintos de los que usas para medir |
| 7 | ★ básico | [Salida estructurada](structured_output.ipynb) | Un modelo de Pydantic como contrato; JSON y JSON Schema; JSON pedido en el prompt frente a un esquema que el servidor impone; qué garantiza un esquema y qué no |
| 8 | ★ básico | [Comprobar la respuesta del modelo](checking_the_answer.ipynb) | La función auxiliar `parse`; validar cada respuesta y volver a preguntar con el error; qué ocurre cuando una respuesta sigue siendo incorrecta o el modelo no responde |
| 9 | ★ básico | [Probar sin un modelo](testing_without_a_model.ipynb) | El modelo detrás de una interfaz; inyección de dependencias; un sustituto del modelo; tests con pytest; elegir el modelo en un solo lugar |
| 10 | ★ básico | [Medir un componente con LLM](measuring_an_llm_component.ipynb) | Ejecuciones guardadas sobre tickets etiquetados; salida inválida, exactitud y matriz de confusión; leer los desacuerdos y encontrar etiquetas erróneas; hasta qué punto se puede confiar en 60 ejemplos |
| 11 | ★ básico | [Comparar ejecuciones](comparing_runs.ipynb) | Tiempo y tokens por ticket; una línea base de reglas por palabras clave; el razonamiento (*thinking*), medido; todas las ejecuciones en una tabla |
| | ★ básico | [Ajustes y secretos](../setup/settings_and_secrets.md), una nota de configuración | Variables de entorno, ficheros `.env`, claves fuera de Git, ajustes tipados: cómo elige un programa su modelo sin editar su código |
| | ★ básico | [Un chatbot con barreras de seguridad, sobre un modelo local o remoto](https://github.com/avidaldo/ai-chat-guardrails), un ejemplo resuelto: niveles 0–2 | Límites de uso, filtros de entrada y de salida y un modelo como juez alrededor de un modelo de chat, cada uno una capa que puedes activar y desactivar, con tests que no necesitan un modelo |
| | profundización | [El mismo ejemplo resuelto](https://github.com/avidaldo/ai-chat-guardrails): nivel 3 | Un filtro semántico, que encuentra las peticiones bloqueadas por su significado, con *embeddings* y una base de datos vectorial |

### Encontrar el texto adecuado

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 12 | ★ básico | [Encontrar el texto adecuado: búsqueda por palabras clave](keyword_search.ipynb) | Por qué un modelo necesita tus documentos; BM25 de forma intuitiva, con la biblioteca `bm25s`; la tasa de aciertos en k; dónde falla la búsqueda por palabras clave; palabras vacías; por qué una puntuación alta no es una respuesta; el lector y la búsqueda juntos |
| | proyecto | [Asistente de normativa](https://github.com/avidaldo/fp-regulations-assistant), el proyecto de PIA: pasos 1–4 | Su lector sobre los mensajes de los estudiantes, tras preguntar solo al modelo; inyección de prompts, con los intentos que contiene su bandeja de entrada; búsqueda por palabras clave sobre las normas; y el lector medido sobre mensajes etiquetados. Sus pasos y sus semanas están en su [plan de trabajo](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |

## Referencias

- Ollama: [la API compatible con OpenAI](https://docs.ollama.com/api/openai-compatibility), [las salidas estructuradas](https://docs.ollama.com/capabilities/structured-outputs) y [su biblioteca de Python](https://github.com/ollama/ollama-python)
- [La biblioteca `openai` de Python](https://github.com/openai/openai-python)
- Gemini: [su endpoint compatible con OpenAI](https://aistudio.google.com/docs/openai), [la API Interactions](https://aistudio.google.com/docs/interactions-overview) y [el SDK Google Gen AI para Python](https://github.com/googleapis/python-genai)
- Pydantic: [modelos](https://docs.pydantic.dev/latest/concepts/models/) y [JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema)
- [bm25s](https://github.com/xhluca/bm25s)
