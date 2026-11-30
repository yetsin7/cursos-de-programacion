# Etapa 10 — Archivos: los datos ya no se pierden

> **Capítulo del libro:** [`10-archivos`](../../../10-archivos/)
> **Archivo de entrada:** `main.py` → `python main.py`

## ¿Qué cambió?

* Tus **favoritos y notas se guardan solos** en `datos_usuario/marcadores.json` y se **recuperan** al volver a abrir el programa.
* Nueva opción **9**: exportar los marcadores a **CSV** (para abrir en Excel o Google Sheets).
* Archivo nuevo: `almacenamiento.py`. Los marcadores aprendieron a convertirse en diccionarios (`a_dict`).

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **`open()` + `with`** | Abre un archivo y lo **cierra siempre**, incluso si hay error | `almacenamiento.py` |
| **Modos `"r"`, `"w"`, `"a"`** | Leer, escribir (reemplaza), agregar al final | `"r"` al cargar, `"w"` al guardar |
| **`encoding="utf-8"`** | Que las tildes y la ñ no se corrompan | todos los `open()` |
| **`pathlib.Path`** | Rutas que funcionan en cualquier sistema operativo | `CARPETA_DATOS / "marcadores.json"` |
| **JSON** | Texto que representa listas/diccionarios; ideal para guardar datos | `json.dump` / `json.load` |
| **CSV** | Tablas en texto plano | `csv.writer` |
| **Serialización** | Convertir objetos a un formato guardable (y volver) | `a_dict()` y `cargar_marcadores()` |
| **Persistencia** | Que los datos sobrevivan al cierre del programa | todo el capítulo |

## Para entenderlo de verdad

* **Los objetos no se guardan directamente.** JSON solo entiende texto, números, listas y diccionarios.
  Por eso cada marcador sabe producir un `dict` (`a_dict`), y al cargar hacemos el camino inverso
  para **reconstruir los objetos**. Fíjate en el polimorfismo: `Nota.a_dict()` extiende al de `Marcador`.
* **¿Por qué `with`?** Sin él, si ocurre un error, el archivo podría quedar abierto. `with` es un
  *administrador de contexto*: garantiza la limpieza (lo estudiarás a fondo en la Etapa 14).
* **Programa defensivo:** un archivo puede faltar (primera vez), estar dañado (alguien lo editó mal)
  o tener filas inválidas. `cargar_marcadores` maneja los tres casos sin romperse. **Nunca confíes
  en datos que vienen de afuera**, aunque los haya escrito tu propio programa.
* **`"w"` borra el contenido anterior.** Si quisieras añadir sin borrar, usarías `"a"`.
* **`.gitignore`:** `datos_usuario/` tiene información personal; por eso se excluye del repositorio.

## Practica

1. Abre `datos_usuario/marcadores.json` con un editor y míralo. Luego modifícalo mal a propósito (borra una llave `}`) y ejecuta el programa.
2. Agrega una opción para **importar** desde el CSV.
3. Guarda la fecha de creación de cada marcador (`datetime`) y muéstrala.

## ¿Qué agregamos en la Etapa 11?

**Nivel intermedio:** comprensiones, generadores y decoradores (para medir tiempos y
registrar acciones), y un buscador con **estadísticas**.
