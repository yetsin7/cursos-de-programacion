# Etapa 12 — Proyecto final (v1.0): el programa básico completo

> **Capítulo del libro:** [`12-proyecto-final`](../../../12-proyecto-final/)
> **Archivo de entrada:** `main.py` → `python main.py`

## ¿Qué cambió?

Cerramos el **nivel básico** con la versión 1.0 y una función que lo integra todo:
el **Plan de lectura** (opción 11). Recorre los capítulos de la mini-Biblia, te dice cuál sigue,
dibuja una **barra de progreso** y recuerda lo leído en `datos_usuario/plan.json`.

## Recorrido: ¿qué capítulo aparece en qué parte del programa?

| Capítulo | Concepto | Dónde lo usa hoy el programa |
|---|---|---|
| 01 Fundamentos | variables, `input`, f-strings | todos los mensajes |
| 02 Operadores | `%`, `/`, comparaciones | `porcentaje` del plan, versículo del día |
| 03 Control de flujo | `while`, `if`, `for` | menú principal, `siguiente()` |
| 04 Funciones | parámetros, `return` | casi todo el código |
| 05 Estructuras | dict, list, tuple, set | `leidos`, `capitulos`, `Biblia._versiculos` |
| 06 Strings | `normalizar`, slicing | buscador, parser de referencias, barra |
| 07 Errores | `try/except`, `raise` | `BibliaError`, `PlanYaTerminado` |
| 08 Módulos | `import`, `__main__` | 8 archivos con una responsabilidad cada uno |
| 09 POO | clases, herencia | `Versiculo`, `Biblia`, `Marcador`, `PlanDeLectura` |
| 10 Archivos | JSON, CSV, `pathlib` | marcadores y plan persistentes |
| 11 Intermedio | comprensiones, decoradores | estadísticas, `@cronometrar` |

## Conceptos nuevos (pequeños, pero útiles)

* **`@classmethod`** (`PlanDeLectura.desde_biblia`): un método que recibe la **clase** en vez del objeto.
  Se usa como *constructor alternativo*: otra forma de crear el objeto.
* **`@staticmethod`** (`_clave`): una función que vive dentro de la clase pero no necesita `self`.
* **`dict.fromkeys(iterable)`**: truco para **quitar repetidos conservando el orden**.
* **`date.today().isoformat()`**: fecha en texto estándar `2026-11-29` (ordenable y fácil de guardar en JSON).
* **Excepción con significado de negocio:** `PlanYaTerminado` no es un "error" malo: es una forma
  clara de decir "ya no hay siguiente". Quien llama decide qué hacer.

## Para entenderlo de verdad

Mira cómo el **diseño en capas** de las etapas anteriores ahora **paga dividendos**: para agregar
el plan de lectura **no tocamos** `modelos.py`, `consulta.py` ni `almacenamiento.py`.
Creamos un archivo (`plan.py`) y agregamos una opción al menú. Esa es la señal de un
buen diseño: **las funciones nuevas se agregan, no se "meten a la fuerza".**

## Practica

1. Agrega una opción para **reiniciar** el plan.
2. Muestra la **fecha** en que leíste cada capítulo (`plan.leidos` ya la guarda).
3. Calcula una **racha**: cuántos días seguidos hay lecturas (pista: `date.fromisoformat`).

## ¿Qué agregamos en la Etapa 13?

El programa sale de "un montón de archivos sueltos" a un **proyecto profesional**: paquete
`biblia/`, **entorno virtual**, `requirements.txt` y `pyproject.toml`.
