# Etapa 13 — Entorno virtual y pip: un proyecto profesional

> **Capítulo del libro:** [`13-entorno-virtual-y-pip`](../../../13-entorno-virtual-y-pip/)
> **Cómo ejecutarlo:** `python -m biblia`   (o `python main.py`)

## ¿Qué cambió?

El programa **sale de la carpeta suelta** y se convierte en un proyecto con forma profesional:

```
etapa_13/
├── biblia/                ← el PAQUETE (todo el código)
│   ├── __init__.py          marca la carpeta como paquete
│   ├── __main__.py          permite:  python -m biblia
│   ├── app.py               el menú principal (antes main.py)
│   ├── consulta.py, modelos.py, ...   (los mismos módulos de antes)
│   └── presentacion.py      NUEVO: usa "rich" si está instalada
├── main.py                atajo para ejecutar
├── requirements.txt       dependencias a instalar con pip
├── pyproject.toml         ficha técnica del proyecto
└── .gitignore             lo que Git debe ignorar (.venv/, datos_usuario/…)
```

## Paso a paso: crear tu entorno virtual

```bash
# 1. Crear el entorno (una carpeta .venv con su propio Python)
python -m venv .venv

# 2. Activarlo
source .venv/bin/activate          # macOS / Linux
.venv\Scripts\activate             # Windows (PowerShell o CMD)

# 3. Instalar las dependencias
pip install -r requirements.txt

# 4. Ejecutar
python -m biblia

# 5. Cuando termines
deactivate
```
Tras instalar `rich` verás los versículos dentro de un recuadro. Sin `rich`, el programa sigue funcionando.

## Conceptos explicados

| Concepto | Qué es |
|---|---|
| **Entorno virtual (`venv`)** | Una copia aislada de Python **por proyecto**, para que las librerías de un proyecto no choquen con las de otro |
| **`pip`** | El instalador de paquetes de Python (`pip install`, `pip list`, `pip freeze`) |
| **`requirements.txt`** | Lista de dependencias: quien clone el proyecto las instala con un solo comando |
| **`pyproject.toml`** | Estándar moderno: nombre, versión, dependencias, comandos del proyecto |
| **Paquete** | Carpeta con `__init__.py` que agrupa módulos |
| **`python -m paquete`** | Ejecuta un paquete como programa (usa `__main__.py`) |
| **Dependencia opcional** | `try: import rich / except ImportError:` → el programa funciona con o sin ella |
| **`.gitignore`** | Archivos que Git no debe subir (`.venv/`, datos personales) |

## Para entenderlo de verdad

* **¿Por qué aislar?** Imagina que el proyecto A necesita la librería `x` versión 1 y el B la versión 2.
  Sin entornos virtuales, uno rompería al otro. Con ellos, cada proyecto tiene **su** carpeta `.venv`.
* **El `.venv` no se sube a GitHub:** pesa cientos de MB y se recrea con `pip install -r requirements.txt`.
  Por eso `requirements.txt` **sí** se sube y `.venv/` **no**.
* **Imports absolutos en un paquete:** `from biblia.errores import BibliaError` funciona desde cualquier lugar
  porque `biblia` es un paquete. Antes dependía de ejecutar el programa **desde** la carpeta.
* **Versiones:** `rich>=13.0` significa "13.0 o superior". Fijar versiones exactas (`==13.7.1`) da
  reproducibilidad; rangos (`>=`) dan flexibilidad. Las aplicaciones suelen fijar; las librerías, flexibilizar.
* **Ruta del proyecto:** los datos del usuario se guardan en `RAIZ_PROYECTO / "datos_usuario"`, calculado
  a partir de `__file__`, así funciona **sin importar desde dónde** ejecutes el programa.

## Practica

1. Crea el `.venv`, instala `rich` y compara cómo se ve el versículo con y sin ella.
2. Ejecuta `pip list` y `pip freeze > requirements-congelado.txt`. ¿Qué diferencia hay con `requirements.txt`?
3. Instala el proyecto en modo editable: `pip install -e .` y ejecuta el comando `biblia`.

## ¿Qué agregamos en la Etapa 14?

**Python avanzado:** *type hints* (anotaciones de tipos), **dataclasses** (adiós al código repetitivo de las
clases), *context managers* y `functools`/`itertools`.
