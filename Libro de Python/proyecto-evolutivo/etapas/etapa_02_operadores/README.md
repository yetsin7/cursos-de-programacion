# Etapa 02 — Operadores: el programa calcula y compara

> **Capítulo del libro:** [`02-operadores`](../../../02-operadores/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió respecto a la Etapa 01?

Busca los comentarios `>>> NUEVO` en `biblia.py`. Ahora el programa:

1. Te pregunta cuántos versículos de Juan 3 has leído y calcula **cuánto te falta** y tu **porcentaje de progreso**.
2. **Compara** valores para saber si terminaste el capítulo.
3. Usa operadores **lógicos** para combinar condiciones.

## Conceptos explicados

### Aritméticos
| Operador | Significa | Ejemplo | Resultado |
|---|---|---|---|
| `+` `-` `*` | suma, resta, multiplicación | `36 - 25` | `11` |
| `/` | división (**siempre** da decimal) | `25 / 36` | `0.694…` |
| `//` | división entera (descarta decimales) | `25 // 10` | `2` |
| `%` | resto de la división | `25 % 10` | `5` |
| `**` | potencia | `2 ** 3` | `8` |

### Comparación → siempre devuelven `True` o `False`
`==` igual · `!=` distinto · `>` `<` mayor/menor · `>=` `<=` mayor/menor o igual.

> ⚠️ **Error clásico:** `=` **guarda** un valor (`x = 5`); `==` **compara** (`x == 5`).

### Lógicos y de pertenencia
* `and` → verdadero solo si **ambos** lados lo son.
* `or` → verdadero si **al menos uno** lo es.
* `not` → invierte el valor.
* `in` → ¿este elemento está dentro de esta lista/texto?

### Otros detalles útiles
* `int("25")` convierte texto en número (necesario porque `input()` devuelve texto).
* `f"{porcentaje:.1f}"` limita a **1 decimal** al mostrar.
* `x += 1` es la forma corta de `x = x + 1`.

## Para entenderlo de verdad

El `%` parece raro, pero es muy útil: `n % 2 == 0` te dice si `n` es **par**,
y `n % 10` te da la **última cifra**. Lo usaremos más adelante para paginar resultados.

## Practica

1. Calcula cuántos capítulos faltan si la Biblia tiene 1189 y llevas 150.
2. Muestra con `and`/`or` si un libro es del Nuevo Testamento *o* de los Evangelios.
3. ¿Qué imprime `print(7 // 2, 7 % 2, 7 / 2)`? Adivina antes de ejecutar.

## ¿Qué agregamos en la Etapa 03?

**Control de flujo:** `if/elif/else` para decidir y `while`/`for` para repetir.
Con eso nace el **menú interactivo** del programa.
