# Etapa 16 — Bases de datos: ¡la Biblia completa!

> **Capítulo del libro:** [`16-bases-de-datos`](../../../16-bases-de-datos/)
> **Cómo ejecutarlo:** `python -m biblia` (necesita que exista `datos/biblia_rv60.sqlite3` en la raíz del libro; si no, usa la mini-Biblia)

## ¿Qué cambió?

El programa deja la mini-Biblia de 13 versículos y lee la **Biblia Reina-Valera 1960 completa**
(**31,103 versículos**, 66 libros) desde una base de datos **SQLite**. Ahora puedes:

* Leer **cualquier** capítulo: `Salmos 119`, `1 Corintios 13`, `Apocalipsis 22`.
* Escribir libros abreviados: `Jn 3:16`, `Gn 1:1`.
* Buscar en toda la Biblia: `amor`, `esperanza`, `gracia`.

**Y casi todo el código anterior sigue igual.** Eso es lo que demuestra el diseño: solo hubo que
agregar `repositorio.py` y cambiar **una línea** en `consulta.py` para elegir la fuente.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **SQLite / `sqlite3`** | Base de datos en un solo archivo, incluida en Python | `repositorio.py` |
| **SQL básico** | `SELECT … FROM … WHERE … ORDER BY`, `BETWEEN`, `LIKE`, `COUNT`, `GROUP BY`, `LIMIT/OFFSET` | cada método del repositorio |
| **Consultas parametrizadas (`?`)** | Pasar valores de forma segura | todas las consultas |
| **Inyección SQL** | Ataque que aprovecha SQL armado con f-strings | `test_parametros_evitan_inyeccion_sql` |
| **`row_factory`** | Acceder a columnas por nombre | `fila["text"]` |
| **`create_function`** | Usar una función de Python dentro del SQL | `norm()` y `limpio()` |
| **Modo solo lectura** | `?mode=ro` protege la Biblia | `connect(...)` |
| **Patrón Repositorio** | Esconder la fuente de datos tras una interfaz | `RepositorioSQLite` |
| **`typing.Protocol`** | Describir una interfaz sin herencia (duck typing) | `FuenteBiblia` |
| **Cursor perezoso** | Traer filas a medida que se recorren | `__iter__` |

## Para entenderlo de verdad

* **¿Por qué una base de datos y no el diccionario?** 31,103 versículos *caben* en un diccionario,
  pero SQL te regala filtrar, ordenar y contar **sin escribir bucles**, y funciona igual con
  millones de filas que no caben en memoria. Compara `contar_por_libro()` (una consulta con `GROUP BY`)
  con el bucle de la Etapa 11.
* **`?` no es un detalle estético: es seguridad.** Si construyes `f"WHERE libro = '{texto}'"` y el usuario
  escribe `'; DROP TABLE verses; --`, ejecutarías su código. Con `?`, ese texto es **solo un dato**.
  La prueba `test_parametros_evitan_inyeccion_sql` lo demuestra.
* **Dejar que la base de datos filtre** (`WHERE norm(text) LIKE ?`) es mucho más rápido que traer todo a
  Python y filtrar allá. Regla: *mueve el trabajo a donde están los datos*.
* **El texto real trae ruido:** `Porque<S>1063</S> de tal manera…` son números Strong (referencias al
  diccionario hebreo/griego). `limpiar_texto` los quita a mano; en la **Etapa 26** lo haremos con regex.
* **Una conexión por hilo:** SQLite no deja usar una conexión desde otro hilo. Lo descubrimos al construir el servidor de la
  Etapa 19 (cada petición llega en un hilo distinto) y lo resolvimos con `threading.local()`. La prueba
  `test_se_puede_usar_desde_varios_hilos` evita que el error regrese.
* **Protocolo vs. herencia:** `Biblia` y `RepositorioSQLite` no comparten clase padre. Solo tienen los
  mismos métodos. Python confía en el **comportamiento**, no en el árbol genealógico.

## Practica

1. Abre la base con `sqlite3 datos/biblia_rv60.sqlite3` y ejecuta: `SELECT long_name, COUNT(*) FROM verses JOIN books USING(book_number) GROUP BY 1 ORDER BY 2 DESC LIMIT 5;`
2. Agrega un método `capitulos_de(libro)` al repositorio que devuelva cuántos capítulos tiene un libro (`SELECT COUNT(DISTINCT chapter)`).
3. ¿Qué pasa si cambias `?mode=ro` por `?mode=rw` y haces un `DELETE`? (¡Hazlo en una copia!)

## ¿Qué agregamos en la Etapa 17?

**Web scraping:** aprenderemos a extraer información de páginas HTML para obtener
un "pensamiento del día" y agregarlo al programa.
