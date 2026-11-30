# Etapa 05 — Estructuras de datos: una mini-Biblia

> **Capítulo del libro:** [`05-estructuras-de-datos`](../../../05-estructuras-de-datos/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió?

Los datos dejan de ser variables sueltas. Ahora hay una **mini-Biblia** (`BIBLIA`) con varios
libros, capítulos y versículos, y el programa permite **leer capítulos, buscar versículos,
elegir uno al azar y guardar favoritos**.

## Las cuatro estructuras (y cuándo usar cada una)

| Estructura | Sintaxis | ¿Orden? | ¿Se modifica? | ¿Repetidos? | Úsala para… |
|---|---|---|---|---|---|
| **Lista** | `[1, 2, 3]` | Sí (por posición) | Sí | Sí | Secuencias que cambian: `favoritos` |
| **Tupla** | `(1, 2, 3)` | Sí | **No** | Sí | Datos fijos o "registros": `("Juan", 3, 16)` |
| **Diccionario** | `{"a": 1}` | Sí (por inserción) | Sí | Claves únicas | Buscar rápido **por clave**: `BIBLIA` |
| **Set** | `{1, 2, 3}` | No | Sí | **No** | Pertenencia y operaciones de conjuntos: `libros_visitados` |

## Conceptos explicados

* **Diccionario anidado:** `BIBLIA["Juan"][3][16]` entra capa por capa.
* **`.get(clave, defecto)`:** consulta segura; evita el error `KeyError` si la clave no existe.
* **`.items()`:** recorre un diccionario como pares `(clave, valor)`.
* **Desempaquetado:** `libro, capitulo, versiculo = tupla` reparte los elementos en variables.
* **`*tupla` al llamar una función:** "desparrama" la tupla como argumentos separados.
* **Operaciones de set:** `&` intersección, `|` unión, `-` diferencia.
* **`in`:** pregunta pertenencia en listas, sets y diccionarios (en sets/dicts es muchísimo más rápido).

## Para entenderlo de verdad

* **Lista vs. tupla:** si los datos representan **una sola cosa con partes** (una referencia
  bíblica = libro + capítulo + versículo) usa tupla; si es **un montón de cosas** que crece, usa lista.
* **Mutabilidad:** si haces `a = [1, 2]` y `b = a`, ¡ambas apuntan a la **misma** lista!
  Para copiar: `b = a.copy()` o `b = list(a)`.
* **Las claves de un diccionario deben ser inmutables** (texto, número, tupla… nunca una lista).
* Los favoritos se **pierden al cerrar** el programa porque viven en memoria. En la Etapa 10 los guardaremos en un archivo.

## Practica

1. Agrega Romanos 8:28 a `BIBLIA` y pruébalo desde el menú.
2. Crea una función `contar_versiculos()` que recorra `BIBLIA` y devuelva el total.
3. Con sets, calcula qué libros tiene `BIBLIA` que **no** están en `LIBROS_DEL_NT`.

## ¿Qué agregamos en la Etapa 06?

**Strings:** buscaremos palabras dentro del texto, daremos formato y entenderemos
referencias escritas por el usuario como `"Juan 3:16"`.
