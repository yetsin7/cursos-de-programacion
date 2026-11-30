# Etapa 30 — Notas personales en SQLite: escritura, transacciones y migraciones

> **Ampliación del recorrido** (sigue al capítulo [`16-bases-de-datos`](../../../16-bases-de-datos/))
> **Prueba rápida:**
> ```bash
> python -m biblia nota agregar "Juan 3:16" "Mi versículo de cabecera" -e fe -e amor
> python -m biblia nota listar --etiqueta fe
> python -m biblia nota buscar cabecera
> ```

## ¿Qué cambió?

Nuevo módulo `biblia/notas.py`: una **segunda base de datos** (`datos_usuario/notas.sqlite3`) con **notas y etiquetas**,
y el subcomando `biblia nota …` con `agregar`, `listar`, `buscar`, `editar` y `borrar`.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **`INSERT` / `UPDATE` / `DELETE`** | Escribir datos (la Biblia era solo `SELECT`) | `RepositorioNotas` |
| **Transacción** | Varias operaciones que se confirman **juntas o ninguna** | `with self._con:` |
| **`commit` / `rollback`** | Confirmar / deshacer | automáticos con `with` |
| **Migraciones** | Cambiar el esquema **sin perder datos** de quien ya usa el programa | `MIGRACIONES`, `_migrar()` |
| **`PRAGMA user_version`** | Guarda la versión del esquema dentro del archivo | `_migrar()` |
| **Clave foránea y `ON DELETE CASCADE`** | Una fila depende de otra; al borrar la nota se borran sus etiquetas | tabla `etiquetas` |
| **`PRAGMA foreign_keys = ON`** | SQLite **no** las verifica salvo que lo actives | constructor |
| **`CHECK`, `NOT NULL`, `PRIMARY KEY`** | Reglas que protege la **propia base** | `MIGRACIONES[0]` |
| **Índice** | Acelera búsquedas por `(libro, capitulo, numero)` | `idx_notas_versiculo` |
| **`JOIN`** | Unir `notas` con `etiquetas` | `listar()` |
| **`":memory:"`** | Base de datos en RAM para pruebas | `test_notas.py` |
| **Subcomandos anidados** | `biblia nota agregar …` | `cli.py` |

## Para entenderlo de verdad

* **Una transacción es "todo o nada".** `agregar` inserta la nota **y** sus etiquetas. Si falla la inserción de una
  etiqueta, sin transacción quedaría una nota a medias. Con `with self._con:`, SQLite **deshace** todo. Hay una prueba
  que **rompe la tabla de etiquetas a propósito** para comprobarlo.
* **Las migraciones son la memoria de tu base de datos.** El día que agregues una columna, los usuarios que ya tienen
  datos **no pueden empezar de cero**. Cada cambio es una migración numerada; el programa mira `user_version`
  y aplica solo las que faltan. **Nunca edites una migración ya publicada: agrega otra.**
* **El esquema también valida.** `CHECK (length(texto) > 0)` y `NOT NULL` garantizan que ni un bug del programa
  pueda guardar una nota vacía. Defensa en profundidad: validamos en Python **y** en la base.
* **Armar SQL con cuidado:** en `listar()` concatenamos *fragmentos fijos* de SQL (`" WHERE " + " AND ".join(...)`), pero
  **todos los valores** siguen viajando por `?`. La regla es: **el texto del usuario nunca se concatena.**
* **Normalizar al guardar** (`Fe`, `fe`, ` PAZ ` → `fe`, `paz`) evita duplicados y simplifica las búsquedas.

## Practica

1. Escribe la migración **3** que agrega la columna `favorita INTEGER NOT NULL DEFAULT 0` a `notas` (`ALTER TABLE … ADD COLUMN`) y una prueba.
2. Agrega `biblia nota exportar` que escriba todas tus notas en un `.md` usando `automatizacion`.
3. ¿Qué pasa si quitas `PRAGMA foreign_keys = ON` y borras una nota? Compruébalo.
