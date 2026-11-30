# Etapa 03 — Control de flujo: nace el menú

> **Capítulo del libro:** [`03-control-de-flujo`](../../../03-control-de-flujo/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió?

El programa ya **no termina solo**: muestra un menú y se repite hasta que eliges `0`.
Tiene tres opciones: leer el Salmo 23, un versículo según el día, y un juego de adivinanza.

## Conceptos explicados

### `if` / `elif` / `else` — decidir
Python evalúa las condiciones **en orden** y ejecuta **solo la primera** que sea verdadera.
`else` atrapa todo lo demás.

```python
if opcion == "1":
    ...
elif opcion == "2":
    ...
else:
    ...
```
> **La sangría (indentación) es sintaxis**, no estética: define qué líneas pertenecen al bloque.

### `while` — repetir mientras algo sea verdadero
```python
while True:      # se repite hasta encontrar un break
    ...
```
Útil cuando **no sabes cuántas veces** hay que repetir (el menú, el juego).

### `for` — recorrer una colección
`for i in range(4)` da `0, 1, 2, 3`. **Los índices empiezan en 0**, por eso el
versículo número `i + 1` está en la posición `i`.

### `break` y `continue`
* `break` → **sale** del bucle inmediatamente.
* `continue` → **salta** el resto de esta vuelta y pasa a la siguiente.

## Para entenderlo de verdad

* Un `while True` sin `break` es un **bucle infinito**. Siempre piensa: *¿qué lo detiene?*
* `elif dia == "1" or dia == "2" or …` funciona pero es largo. En la Etapa 05 lo
  reemplazaremos con `dia in ("1", "2", "3", "4", "5")` y con un diccionario.
* `respuesta.isdigit()` es un **método** de los textos (los veremos en la Etapa 06).

## Practica

1. Agrega una opción 4 que cuente de 1 a 10 con un `for`.
2. Limita el juego a 5 intentos como máximo.
3. Haz que la opción 2 acepte también el texto `"lunes"`, `"martes"`…

## ¿Qué agregamos en la Etapa 04?

**Funciones:** convertiremos cada opción del menú en una función con nombre,
parámetros y valor de retorno. El código quedará mucho más ordenado.
