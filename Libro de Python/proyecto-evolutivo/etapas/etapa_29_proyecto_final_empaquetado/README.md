# Etapa 29 — Empaquetado y cierre: de un script a una herramienta instalable

> **Capítulo del libro:** [`29-proyecto-biblia`](../../../29-proyecto-biblia/)
> **Instalar el proyecto:** `pip install -e ".[dev]"` → desde ahí tienes el comando **`biblia`** en tu terminal.

## ¿Qué cambió?

Casi nada en el código… y **todo** en cómo se entrega. El programa ahora se puede **instalar** como cualquier
herramienta profesional:

```bash
python -m venv .venv && source .venv/bin/activate     # (Windows: .venv\Scripts\activate)
pip install -e ".[dev]"            # instala el proyecto en modo editable + pytest
biblia leer "Juan 3:16"            # ¡ya es un comando de tu sistema!
biblia --version
pytest                             # ejecuta las pruebas
```

Extras opcionales según lo que quieras usar (`pip install ".[web,ciencia]"`):

| Extra | Instala | Para las etapas |
|---|---|---|
| `bonito` | rich | 13 |
| `datos` | beautifulsoup4, requests | 17, 19 |
| `web` | django, fastapi, uvicorn, httpx | 20, 21 |
| `ciencia` | pandas, matplotlib, numpy, scikit-learn | 22, 23 |
| `ia` | anthropic | 24 |
| `dev` | pytest | 15 en adelante |

## Conceptos explicados

| Concepto | Qué es |
|---|---|
| **Paquete distribuible** | Un proyecto con `pyproject.toml` que `pip` sabe instalar |
| **`pip install -e .`** | Instalación **editable**: los cambios en el código se ven al instante |
| **`[project.scripts]`** | Convierte una función en un **comando** (`biblia`) |
| **Versión única** | `biblia/__init__.py` define `__version__`; `pyproject` la lee (`dynamic`) |
| **Extras opcionales** | Dependencias que solo instala quien las necesita |
| **Versionado semántico** | `MAYOR.MENOR.PARCHE`: cambios incompatibles · funciones nuevas · arreglos |
| **`BIBLIA_BD`** | Variable de entorno para decir dónde está la base de datos cuando el programa está instalado |

## Para entenderlo de verdad

* **Instalar ≠ copiar archivos.** Al instalar, Python registra el paquete y crea el comando. Por eso
  `biblia` funciona **desde cualquier carpeta**. (Y por eso el programa necesita saber dónde está la base de
  datos: `BIBLIA_BD=/ruta/biblia_rv60.sqlite3 biblia dia`.)
* **El núcleo no depende de nada.** `dependencies = []`: el menú, la CLI, la lectura, los marcadores, las
  exportaciones y la búsqueda funcionan solo con la biblioteca estándar. Lo demás es **opcional** y el programa
  lo avisa con gusto si falta (`Instala beautifulsoup4…`). Esa es una decisión de diseño que viene desde la Etapa 13.
* **Para publicar** en PyPI: `pip install build twine`, luego `python -m build` y `twine upload dist/*`. Antes
  decide el **nombre** (que esté libre), la **licencia** y revisa que no incluyes datos personales.

## Lo que construiste: 29 etapas, un programa

| # | Capítulo | Lo que sumó "Mi Biblia en Python" |
|---|---|---|
| 01 | Fundamentos | Mostrar un versículo y saludar |
| 02 | Operadores | Progreso de lectura (porcentajes) |
| 03 | Control de flujo | Menú interactivo y juego |
| 04 | Funciones | Código ordenado en funciones |
| 05 | Estructuras de datos | Mini-Biblia (dicts), favoritos (listas) |
| 06 | Strings | Referencias y buscador tolerante a acentos |
| 07 | Manejo de errores | Excepciones propias; el programa no se cae |
| 08 | Módulos | Varios archivos; versículo del día |
| 09 | POO | `Versiculo`, `Biblia`, favoritos y notas |
| 10 | Archivos | Persistencia JSON y exportación CSV |
| 11 | Nivel intermedio | Estadísticas, decoradores, generadores |
| 12 | Proyecto final | Plan de lectura (v1.0 básica) |
| 13 | Entorno virtual y pip | Paquete `biblia/`, `requirements.txt`, `pyproject.toml` |
| 14 | Python avanzado | Dataclasses, type hints, `lru_cache` |
| 15 | Testing | Pruebas con unittest y pytest, TDD |
| 16 | Bases de datos | **La Biblia completa** en SQLite |
| 17 | Web scraping | Devocional extraído de HTML |
| 18 | Automatización | Exportar a Markdown, respaldos, tareas programadas |
| 19 | APIs REST | Servidor HTTP y cliente |
| 20 | Django | Sitio web |
| 21 | FastAPI | API moderna con documentación |
| 22 | Data Science | Análisis con pandas y gráficos |
| 23 | Machine Learning | Versículos parecidos (TF-IDF) |
| 24 | Inteligencia Artificial | Asistente con RAG |
| 25 | Scripts y herramientas | CLI con `argparse` |
| 26 | Regex | Referencias flexibles y búsqueda exacta |
| 27 | Concurrencia | Hilos, procesos y asyncio medidos |
| 28 | Logging y configuración | Logs, TOML y variables de entorno |
| 29 | Empaquetado | Comando `biblia` instalable |

## ¿Y ahora?

Las etapas **30 en adelante** siguen creciendo el mismo programa (notas personales en SQLite, rendimiento con
índices, automatización con CI y contenedores). Mira el [README del proyecto evolutivo](../../README.md).
