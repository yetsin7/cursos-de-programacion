# Etapa 31 — Rendimiento: medir, entender y optimizar

> **Ampliación del recorrido** (sigue al capítulo [`27-concurrencia`](../../../27-concurrencia/) y a `14-python-avanzado`)
> **Mide tú mismo:** `python -m herramientas.medir_busqueda` · **Úsalo:** `python -m biblia buscar "amor dios" --exacta`

## ¿Qué cambió?

Buscar "amor" recorría los **31,103 versículos** cada vez. Ahora hay un **índice invertido** (`biblia/indice.py`),
la misma idea que usan los buscadores de verdad: se construye una vez (~1 s) y luego cada búsqueda toma
**fracciones de milisegundo**. Además permite buscar **varias palabras a la vez** (`amor dios`).

El script `herramientas/medir_busqueda.py` te muestra la diferencia con **tus números reales**.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Complejidad (Big-O)** | Cómo crece el tiempo al crecer los datos: recorrer todo es O(n) | búsqueda lineal |
| **Índice invertido** | `palabra → conjunto de posiciones de documentos` | `IndiceInvertido` |
| **`defaultdict(set)`** | Diccionario que crea el conjunto vacío solo | `_indice` |
| **Intersección de sets** | Documentos que tienen **todas** las palabras | `set.intersection` |
| **Costo inicial vs. costo por consulta** | Construir caro una vez para consultar barato mil veces | índice |
| **`timeit`** | Medir tiempos repitiendo la prueba (una sola medición engaña) | `medir_busqueda.py` |
| **`cProfile` / `pstats`** | Ver **qué función** consume el tiempo | `medir_busqueda.py` |
| **Oráculo en las pruebas** | Comparar la versión rápida con la simple y obviamente correcta | `test_coincide_con_la_busqueda_lineal…` |
| **Carga perezosa** | Construir el índice solo si se usa | `_indice()` en `cli.py` |

## Para entenderlo de verdad

* **"La optimización prematura es la raíz de todos los males" (Knuth).** No optimizamos hasta **medir** y comprobar que
  importa. Una búsqueda de 0.3 s es aceptable para una persona; optimizamos aquí **para aprender la técnica** y porque
  la API (Etapa 21) puede recibir miles de consultas.
* **Optimizar es cambiar la estructura de datos, no "escribir código más rápido".** Pasar de una **lista que se
  recorre** a un **diccionario que se consulta** convierte O(n) en casi O(1). Ningún truco de sintaxis logra eso.
* **Un trade-off honesto:** el índice gasta **memoria** y **tiempo de arranque**. Si el programa se ejecutara una sola
  vez por búsqueda (como un comando suelto), construirlo cada vez **no compensa**: por eso en la CLI solo se construye
  con `--exacta`. En un servidor que vive horas, compensa mucho.
* **Semántica distinta, resultados distintos:** el índice busca **palabras completas** (como `--exacta` de la Etapa 26);
  la búsqueda lineal original busca **pedazos** (`amor` dentro de `clamor`). Una optimización **no debe cambiar lo
  que significa el resultado** sin que lo sepas: por eso las pruebas comparan contra el oráculo con la *misma*
  definición de "palabra completa".
* **Empieza por la palabra más rara:** `sorted(..., key=len)` intersecta primero el conjunto más pequeño. Con
  `amor dios`, "amor" tiene menos versículos que "dios": ¡menos trabajo!

## Practica

1. Ejecuta `python -m herramientas.medir_busqueda` y anota los "× más rápido". ¿Cuántas búsquedas hacen falta para que valga la pena construir el índice?
2. Agrega `buscar_frase("vida eterna")` que, tras filtrar con el índice, confirme que las palabras son **consecutivas**.
3. Mide la memoria del índice con `tracemalloc`. ¿Te parece caro?
