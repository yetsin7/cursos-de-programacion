# Etapa 24 — Inteligencia Artificial: un asistente de estudio (RAG)

> **Capítulo del libro:** [`24-inteligencia-artificial`](../../../24-inteligencia-artificial/)
> **Ejecutar:** `python -m biblia` → opción **17** (sin clave: *modo ensayo*, muestra el prompt)
> **Con IA real:** `pip install anthropic` y `export ANTHROPIC_API_KEY="tu-clave"`

## ¿Qué cambió?

Opción **17 – Asistente de estudio**: haces una pregunta ("¿Qué dice la Biblia sobre el miedo?"), el programa
**busca versículos relevantes** (Etapa 23), se los entrega a un **modelo de lenguaje** como contexto y le pide
que responda **citándolos**. Sin clave de API funciona en **modo ensayo** y te muestra el prompt exacto.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **LLM** | Modelo de lenguaje que genera texto a partir de un prompt | `modelo_claude` |
| **Prompt** | El texto que le envías al modelo (instrucciones + contexto + pregunta) | `construir_prompt` |
| **RAG** | *Retrieval-Augmented Generation*: recuperar datos reales y dárselos al modelo | `Asistente.preguntar` |
| **Alucinación** | El modelo inventa información con seguridad | por qué existe RAG |
| **Grounding** | Anclar la respuesta a fuentes verificables | regla "usa SOLO el CONTEXTO" |
| **Inyección de dependencias** | El modelo es un parámetro (una función) | `Asistente(buscador, modelo)` |
| **Doble de prueba** | Un objeto falso que sustituye a uno real en las pruebas | `BuscadorFalso` |
| **Variables de entorno** | Guardar secretos fuera del código | `os.environ["ANTHROPIC_API_KEY"]` |
| **Degradación elegante** | Sin clave/librería: el programa sigue funcionando | `elegir_modelo()` |

## Para entenderlo de verdad

* **Un LLM no es una base de datos.** Aprendió patrones de texto; no "consulta" la Biblia: la **recuerda
  imperfectamente**. Pedirle "dame Romanos 8:28" puede salir bien... o inventar. Por eso **no confiamos en su
  memoria**: nuestro programa busca el texto verdadero en SQLite y se lo da.
* **El prompt es código.** Tiene estructura (rol, reglas, contexto, pregunta) y se prueba: `test_el_prompt_incluye_contexto_y_pregunta`
  verifica que la regla "no inventes citas" **viaja siempre** en el prompt.
* **Probar sin IA:** pasar el modelo como función nos permite probar **toda** la lógica (contexto, flujo, caso sin
  resultados) sin internet, sin gastar dinero y con resultados repetibles.
* **Secretos:** una clave de API pegada en el código y subida a GitHub **se roba en minutos**. Se lee de una
  variable de entorno (o de un `.env` ignorado por git, Etapa 28).
* **Siempre cita y verifica.** Aunque RAG reduce los errores, el asistente es un **ayudante**; los versículos
  citados se muestran al final para que **leas la fuente tú mismo**.

## Practica

1. Ejecuta la opción 17 en modo ensayo y lee el prompt completo. ¿Qué cambiarías?
2. Agrega al prompt la instrucción "responde en máximo 5 líneas" y observa el cambio.
3. Crea `modelo_eco(prompt)` que devuelva solo las citas del contexto y úsalo con `Asistente(..., modelo=modelo_eco)`.

## ¿Qué agregamos en la Etapa 25?

**Scripts y herramientas de línea de comandos:** `python -m biblia leer "Juan 3:16"` con `argparse`,
subcomandos y salida bonita, sin pasar por el menú.
