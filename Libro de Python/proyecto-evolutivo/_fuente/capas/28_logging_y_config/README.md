# Etapa 28 — Logging y configuración: un programa que se puede operar

> **Capítulo del libro:** [`28-logging-y-config`](../../../28-logging-y-config/)
> **Prueba rápida:** `BIBLIA_NIVEL_LOG=DEBUG python -m biblia dia` y luego mira `logs/biblia.log`

## ¿Qué cambió?

* Los `print` de diagnóstico (`⏱ buscar tardó…`) pasan a **logs**: ya no ensucian la pantalla, pero quedan registrados
  en `logs/biblia.log` con fecha, nivel y origen.
* Las opciones salen del código: archivo **`config.toml`** + variables de entorno **`BIBLIA_*`**.
* Los errores inesperados se guardan **con traceback completo** en el log y al usuario se le da un mensaje claro.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **`logging`** | Mensajes con **nivel**, hora y origen | `registro.py` |
| **Niveles** | DEBUG < INFO < WARNING < ERROR < CRITICAL | `nivel_log` |
| **Logger por módulo** | `logging.getLogger(__name__)` | `utilidades.py`, `almacenamiento.py` |
| **Handlers** | A dónde van los mensajes: consola, archivo… | `registro.configurar` |
| **`RotatingFileHandler`** | El log no crece infinito (rota a 500 KB) | `registro.py` |
| **`log.exception`** | Guarda el error **con traceback** | `cli.main` |
| **Formato `%s` perezoso** | `log.info("x %s", valor)`: no formatea si el nivel está apagado | `cronometrar` |
| **TOML + `tomllib`** | Archivo de configuración legible, incluido en Python | `config.toml` |
| **Variables de entorno** | Configuración desde afuera del programa | `BIBLIA_NIVEL_LOG` |
| **Prioridad de configuración** | defaults < archivo < entorno | `configuracion.cargar` |
| **`__post_init__`** | Validar una dataclass al crearla | `Configuracion` |
| **`.env` / `.env.example`** | Plantilla pública de variables; el real se ignora en git | raíz |

## Para entenderlo de verdad

* **Quien configura es el punto de entrada, no las bibliotecas.** Cada módulo solo hace `log = getLogger(__name__)`
  y escribe mensajes. `cli.main` decide **a dónde van**. Así `biblia` funciona como librería sin imponer logs a nadie.
* **Dos audiencias, dos canales:** al *usuario* le muestras `Error: no tengo el libro «Narnia»` (consola); al
  *desarrollador* le guardas **el detalle técnico** (archivo). Mezclarlos confunde a ambos.
* **Nunca registres secretos** (claves de API, contraseñas) ni datos personales en los logs.
* **Configuración inválida = fallar rápido y claro.** `max_resultdos` (con typo) **falla al arrancar** con
  "opciones desconocidas", en vez de ignorarse en silencio y dejarte horas preguntándote por qué no funciona.
* **Las variables de entorno son texto:** `"99"` no es `99`. `_convertir` hace el cambio de tipo y valida. Es
  una fuente muy común de errores ("`'0'` es verdadero porque es un texto no vacío").
* **Los secretos van en el entorno, no en `config.toml`** (que se sube al repositorio). Por eso existe `.env.example`
  (público, sin secretos) y `.env` (privado, en `.gitignore`).

## Practica

1. Ejecuta con `BIBLIA_NIVEL_LOG=DEBUG` y abre `logs/biblia.log`: ¿qué registró?
2. Pon `nivel_log = "CHISME"` en `config.toml` y observa el error.
3. Agrega la opción `idioma = "es"` a `Configuracion` (con su validación y prueba).

## ¿Qué agregamos en la Etapa 29?

**Cierre del recorrido:** empaquetamos el programa (`pip install .`), creamos el comando `biblia`, y
repasamos qué construimos y hacia dónde seguir.
