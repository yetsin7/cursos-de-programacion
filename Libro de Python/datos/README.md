# Carpeta `datos/` — Recursos compartidos del libro

Esta carpeta contiene archivos de datos reales que se usan en los ejercicios
y proyectos del libro. Son datos reales que permiten aprender con contexto.

---

## Archivos disponibles

### `biblia_rv60.sqlite3`
**La Santa Biblia — Reina Valera 1960 con números Strong**

Base de datos SQLite3 con el texto completo de la Biblia en español.

| Tabla | Descripción | Filas |
|---|---|---|
| `books` | 66 libros con nombre corto, nombre largo y color | 66 |
| `verses` | Todos los versículos con texto y números Strong | 31,103 |
| `info` | Metadatos de la versión (descripción, idioma, etc.) | 8 |

**Estructura de `books`:**
```
book_number (10=Génesis, 20=Éxodo, ..., 660=Apocalipsis)
short_name  (Gn, Ex, Lv, ...)
long_name   (Génesis, Éxodo, Levítico, ...)
book_color  (color hex para UI)
```

**Estructura de `verses`:**
```
book_number  → referencia al libro
chapter      → número de capítulo
verse        → número de versículo
text         → texto del versículo (incluye <S>NNNN</S> con números Strong)
```

**Nota sobre los números Strong:**
El texto incluye marcas `<S>1234</S>` que son referencias al diccionario Strong,
una herramienta de estudio bíblico que mapea cada palabra al hebreo/griego original.
Los ejercicios del libro muestran cómo limpiar este texto y también cómo usarlo.

**Capítulo que usa esta base de datos:**
→ `26-proyecto-biblia/` — Proyecto completo: app de lectura bíblica

**También se usa como dataset en:**
→ `16-bases-de-datos/` — Ejercicios de SQL con datos reales
→ `22-data-science/` — Análisis de texto bíblico con Pandas

---

*Esta base de datos se incluye únicamente con fines educativos.*
