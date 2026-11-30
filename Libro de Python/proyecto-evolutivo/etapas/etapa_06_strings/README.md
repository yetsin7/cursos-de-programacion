# Etapa 06 — Strings: el programa entiende texto

> **Capítulo del libro:** [`06-strings`](../../../06-strings/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió?

* Ahora escribes referencias **como una persona**: `  juan 3:16 `, `GÉNESIS 1:1`, `genesis 1:1`.
* Hay **búsqueda de palabras**: la palabra encontrada se resalta en MAYÚSCULAS.
* Los resultados salen **alineados** y los textos largos se **resumen** con `...`.

## Conceptos explicados

| Concepto | Ejemplo | Para qué sirve aquí |
|---|---|---|
| **Métodos de limpieza** | `.strip()`, `.lower()` | Ignorar espacios y mayúsculas |
| **`.translate()` + `str.maketrans`** | `"Génesis"` → `"genesis"` | Ignorar acentos |
| **`.partition()` / `.rpartition()`** | `"3:16".partition(":")` | Separar `"juan 3:16"` en partes |
| **`.find()` y `in`** | `"amor" in texto` | Saber si una palabra está |
| **Slicing** | `texto[:50]`, `texto[a:b]` | Cortar pedazos |
| **`.upper()`, `.title()`** | `"ana".title()` → `"Ana"` | Cambiar mayúsculas |
| **`.center()`, `.ljust()`** | `ref.ljust(14)` | Alinear columnas |
| **`", ".join(lista)`** | `"a, b, c"` | Unir textos con un separador |
| **f-strings** | `f"{n} resultado(s)"` | Armar mensajes |
| **Expresión generadora** | `", ".join(f(x) for x in lista)` | Unir transformando cada elemento (la verás en la Etapa 11) |

## Para entenderlo de verdad

* **Los strings son inmutables.** `texto.upper()` **no** cambia `texto`: devuelve uno nuevo.
  Debes guardar el resultado: `texto = texto.upper()`.
* **Slicing:** `texto[inicio:fin]` incluye `inicio` pero **no** `fin`. `texto[:5]` = los primeros 5.
  Los negativos cuentan desde el final: `texto[-3:]` = los últimos 3.
* **¿Por qué `rpartition(" ")`?** Porque hay libros con espacios ("1 Corintios"). Separando por
  el **último** espacio, `"1 Corintios 13:4"` → `("1 Corintios", " ", "13:4")`. Con el primer
  espacio fallaría.
* **Normalizar** (dejar todo en una forma estándar) antes de comparar es una técnica clave
  en cualquier buscador.
* Este parser es **frágil** (no entiende `"Juan 3:16-18"`). En la Etapa 26 lo reemplazaremos
  con **expresiones regulares**, que son la herramienta correcta para este problema.

## Practica

1. Haz que `normalizar` también quite signos de puntuación (`.replace(",", "")`).
2. Muestra cuántas veces aparece la palabra buscada en total con `.count()`.
3. ¿Qué devuelve `"Juan 3:16".split()`? ¿Y `"Juan 3:16".split(":")`? Pruébalo en la consola.

## ¿Qué agregamos en la Etapa 07?

**Manejo de errores:** `try/except` y excepciones propias para que un dato inválido
no haga caer el programa.
