# Etapa 11 — Nivel intermedio: comprensiones, generadores y decoradores

> **Capítulo del libro:** [`11-nivel-intermedio`](../../../11-nivel-intermedio/)
> **Archivo de entrada:** `main.py` → `python main.py`

## ¿Qué cambió?

* Opción **10 — Estadísticas**: versículos por libro, palabras más usadas (con barras `█`), los más largos.
* La **búsqueda** ahora muestra cuánto tardó (`⏱ buscar tardó 0.04 ms`) gracias a un **decorador**.
* `modelos.py` ganó un **generador** (`buscar_perezoso`).

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Comprensión de lista** | `[v for v in biblia if v.contiene(x)]` | `modelos.py` |
| **Comprensión de dict / set** | `{libro: n for ...}`, `{x for ...}` | `estadisticas.py` |
| **Expresión generadora** | `(v for v in ...)` — como una comprensión pero perezosa | `versiculos_de()` |
| **Generador (`yield`)** | Función que entrega valores de uno en uno | `buscar_perezoso()` |
| **Decorador** | Función que *envuelve* a otra para agregarle comportamiento | `@cronometrar`, `@registrar_uso` |
| **`*args` / `**kwargs`** | Aceptar cualquier cantidad de argumentos | `envoltura(*args, **kwargs)` |
| **`functools.wraps`** | Que la función decorada conserve su nombre | `utilidades.py` |
| **`Counter`** | Diccionario que cuenta | `frecuencia_de_palabras()` |
| **`enumerate`, `sorted(key=lambda)`** | Numerar y ordenar a medida | `estadisticas.resumen()` |

## Para entenderlo de verdad

* **Una comprensión es un `for` + `if` + `append` en una línea.**
  `[x*2 for x in nums if x > 0]` ≡ crear lista vacía, recorrer, filtrar, agregar. Si te cuesta leerla,
  úsala solo cuando quepa en **una idea** (si necesitas dos `if` y un `else`, usa un bucle normal).
* **Lista vs. generador:** una lista guarda **todos** los resultados en memoria; un generador
  calcula **uno cuando se lo piden**. Para 31,103 versículos casi da igual; para 31 millones de
  filas, es la diferencia entre funcionar y quedarse sin memoria.
  Los generadores **se consumen**: solo se pueden recorrer una vez.
* **Un decorador no es magia:** `@cronometrar` sobre `buscar` es solo `buscar = cronometrar(buscar)`.
  `cronometrar` recibe la función, devuelve `envoltura` (que llama a la original), y por eso
  puedes agregar medición, registro, permisos, caché… **sin editar la función original**.
* **Closures:** `envoltura` "recuerda" la variable `funcion` aunque `cronometrar` ya terminó.
  Eso es un *closure*, y es lo que hace funcionar a los decoradores.

## Practica

1. Crea un decorador `@solo_una_vez` que impida ejecutar una función dos veces.
2. Usa `next(biblia.buscar_perezoso("amor"), None)` para obtener solo el primer resultado.
3. Con `Counter`, ¿cuál es el libro con más versículos? (pista: `.most_common(1)`).

## ¿Qué agregamos en la Etapa 12?

**Proyecto integrador:** revisamos y consolidamos todo lo del nivel básico en una
versión 1.0 estable, con un recorrido de lo aprendido.
