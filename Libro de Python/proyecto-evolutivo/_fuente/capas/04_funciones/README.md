# Etapa 04 — Funciones: el código se organiza

> **Capítulo del libro:** [`04-funciones`](../../../04-funciones/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió?

El programa hace **lo mismo** que en la Etapa 03, pero ahora está dividido en funciones.
Esto se llama **refactorizar**: cambiar la estructura interna sin cambiar el comportamiento.
Es más fácil de leer, de probar y de ampliar.

## Conceptos explicados

| Concepto | Qué es | Ejemplo en el programa |
|---|---|---|
| **`def`** | Define una función (no la ejecuta) | `def mostrar_menu(...)` |
| **Parámetro** | Variable que recibe un dato de entrada | `nombre_usuario` |
| **Argumento** | El valor real que pasas al llamarla | `mostrar_menu("Ana")` |
| **`return`** | Devuelve un resultado y termina la función | `return True` |
| **Valor por defecto** | Parámetro opcional | `secreto=23`, `max_intentos=5` |
| **Docstring** | Documentación de la función | `"""Devuelve ..."""` |
| **Constante** | Valor fijo, nombrado en MAYÚSCULAS | `NOMBRE_APP` |
| **`lambda`** | Función mínima de una sola expresión | `es_numero` |
| **`__name__ == "__main__"`** | Ejecuta `main()` solo si corres este archivo | final del archivo |

## Para entenderlo de verdad

* **Definir ≠ ejecutar.** `def saludar(): ...` no imprime nada hasta que escribes `saludar()`.
* **`print` ≠ `return`.** `print` *muestra* algo en pantalla. `return` *entrega* un valor
  para seguir usándolo. Fíjate: `versiculo_del_dia` **devuelve** el texto y es `main()`
  quien decide imprimirlo. Esa separación hace la función reutilizable (¡y testeable!).
* **Una función = una tarea.** Si tu función necesita la palabra "y" para describirse
  ("lee el salmo *y* guarda los datos"), probablemente son dos funciones.
* **Ámbito (scope):** las variables creadas dentro de una función **no existen fuera**.
  Por eso los datos viajan por parámetros y `return`.

## Practica

1. Crea `contar_versiculos(lista)` que devuelva cuántos versículos tiene una lista.
2. Agrega un parámetro `mayusculas=False` a `leer_salmo` que muestre el texto en mayúsculas.
3. Llama a `formatear_referencia` usando **argumentos con nombre**:
   `formatear_referencia(versiculo=16, libro="Juan", capitulo=3)`.

## ¿Qué agregamos en la Etapa 05?

**Estructuras de datos:** listas, tuplas, diccionarios y conjuntos. Dejaremos de tener
un solo salmo "a mano" y organizaremos *varios* libros, capítulos y versículos.
