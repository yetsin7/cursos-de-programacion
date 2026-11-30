# Etapa 32 — Calidad y entrega: CI, linting y Docker

> **Ampliación del recorrido** (cierra el ciclo de [`15-testing`](../../../15-testing/) y [`13-entorno-virtual-y-pip`](../../../13-entorno-virtual-y-pip/))
> **Local:** `pip install ruff` → `ruff check .` · `pytest -q`

## ¿Qué cambió?

La **lógica** del programa no cambió: se agregó la **infraestructura de un proyecto serio**. Al pasar `ruff check .` por primera vez
encontró 34 detalles reales (imports desordenados, un `raise` sin `from`, lambdas en bucles que capturaban mal la variable…);
esta etapa los **corrige** y por eso verás pequeños cambios en varios archivos. Justo para eso sirve un linter.

| Archivo | Qué hace |
|---|---|
| `.github/workflows/ci.yml` | **GitHub Actions**: en cada *push* y *pull request* instala el proyecto, pasa `ruff` y ejecuta las pruebas en Python 3.11, 3.12 y 3.13 |
| `pyproject.toml` (`[tool.ruff]`) | Reglas del **linter**: errores, imports ordenados, bugs probables |
| `Dockerfile` + `.dockerignore` | Empaqueta el programa en una **imagen** que corre igual en cualquier máquina |
| `Makefile` | Atajos: `make prueba`, `make estilo`, `make docker` |
| `CONTRIBUIR.md` | Guía para quien quiera colaborar |

## Conceptos explicados

| Concepto | Qué es |
|---|---|
| **Linter (`ruff`)** | Lee tu código **sin ejecutarlo** y avisa de errores, variables sin usar, imports desordenados… |
| **Integración continua (CI)** | Un servidor ejecuta tus pruebas automáticamente en cada cambio |
| **Matriz de versiones** | Probar en varias versiones de Python a la vez |
| **Contenedor / imagen Docker** | El programa + su entorno empaquetados; "en mi máquina funciona" deja de ser excusa |
| **Caché de capas** | Copiar primero lo que cambia poco para que Docker reconstruya rápido |
| **Usuario sin privilegios** | El contenedor **no** corre como `root` (seguridad) |
| **Variables de entorno en CI** | `BIBLIA_BD` (Etapa 29) le dice al programa dónde está la base |

## Para entenderlo de verdad

* **CI es una promesa de equipo:** "la rama principal siempre pasa las pruebas". Si alguien rompe algo, **el robot lo
  dice en minutos**, no un usuario en semanas. Sin pruebas (Etapa 15), CI no tendría nada que verificar: todo lo
  anterior **se apoya**.
* **El linter no es un juez de estilo:** `ruff` detecta **bugs reales** (regla `B`): `except:` vacío, argumentos mutables
  por defecto, variables que nunca se usan. Cuesta segundos y evita horas de depuración.
* **Honestidad sobre lo verificado:** `ruff` y las pruebas se ejecutaron localmente al construir esta etapa. El flujo de
  **GitHub Actions** y la **imagen Docker** son configuración estándar, pero **dependen de tu entorno** (tu repositorio,
  Docker instalado, dónde guardes la base de datos): pruébalos tú y ajusta las rutas (por ejemplo `BIBLIA_BD`).
* **Los datos grandes no van en la imagen:** la base de la Biblia se **monta** como volumen (`-v`) en vez de copiarse.
  Imágenes pequeñas = más rápidas de construir y de descargar.

## Practica

1. Instala `ruff`, ejecuta `ruff check .` y arregla lo que reporte con `ruff check . --fix`.
2. Agrega la regla `"SIM"` (simplificar código) a `select` y mira qué sugiere.
3. Construye la imagen (`make docker`) y ejecuta `docker run --rm mi-biblia --version`.

## ¿Qué sigue?

Tienes un proyecto completo con **32 etapas** que puedes seguir ampliando: una app móvil o de escritorio, el
despliegue real de la API, búsqueda semántica con *embeddings*, plan de lectura anual, sincronización de notas…
Mira el [README del proyecto evolutivo](../../README.md) para ideas y retos.
