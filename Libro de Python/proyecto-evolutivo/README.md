# 🌱 Proyecto evolutivo — "Mi Biblia en Python"

> **Un solo programa que crece capítulo a capítulo.**
> Empieza con 10 líneas que muestran un versículo y termina como una herramienta instalable con menú,
> comandos, sitio web, API, análisis de datos, búsqueda inteligente y asistente con IA.

Aprender Python con ejercicios sueltos enseña *sintaxis*. Construir **un programa de verdad** enseña
*para qué sirve cada concepto* y *cómo encajan entre sí*. Por eso, cada capítulo del libro tiene una
**etapa** aquí: la misma aplicación, un paso más adelante.

---

## Cómo usar este proyecto

1. Lee el capítulo del libro (por ejemplo [`04-funciones`](../04-funciones/)).
2. Abre la etapa del mismo número: [`etapas/etapa_04_funciones/`](etapas/etapa_04_funciones/).
3. Lee su **`README.md`**: explica qué cambió, **cada concepto nuevo** y *por qué* se hizo así.
4. Ejecuta el programa y **busca los comentarios `>>> NUEVO`** (o compara con la etapa anterior).
5. Haz los ejercicios de "Practica" al final de cada README.

> 💡 **Tip para ver exactamente qué cambió** entre dos etapas:
> `diff -ru etapas/etapa_05_* etapas/etapa_06_*` (o la comparación de carpetas de VS Code).

Cada etapa es **completa y ejecutable por sí sola**: no necesitas haber ejecutado las anteriores.

### Cómo ejecutar cada etapa

| Etapas | Comando (dentro de la carpeta de la etapa) |
|---|---|
| 01 – 07 | `python biblia.py` |
| 08 – 12 | `python main.py` |
| 13 – 32 | `python -m biblia` (menú) · `python -m biblia leer "Juan 3:16"` (comandos, desde la 25) |

Las etapas 01–12 solo usan lo que viene con Python. Desde la 13 el núcleo **sigue sin necesitar nada externo**;
las funciones avanzadas piden librerías **opcionales** (cada README dice cuáles y cómo instalarlas). Para tenerlo todo:

```bash
cd etapas/etapa_32_calidad_y_entrega
python -m venv .venv && source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[todo]"                                  # o por partes: ".[web]", ".[ciencia]"...
python -m pytest -q                                       # ejecuta las pruebas
```

A partir de la etapa 16 el programa usa la **Biblia completa** de [`../datos/`](../datos/)
(31,103 versículos). Si no la encuentra, usa la mini-Biblia de ejemplo; con `BIBLIA_BD=/ruta/al/archivo` puedes
indicar otra ubicación.

---

## Las etapas

### 🟢 Nivel básico — del "hola" al programa completo

| Etapa | Capítulo | Qué gana el programa | Concepto estrella |
|---|---|---|---|
| [01](etapas/etapa_01_fundamentos/) | Fundamentos | Saluda y muestra un versículo | variables, `input`, f-strings |
| [02](etapas/etapa_02_operadores/) | Operadores | Calcula tu progreso de lectura | `%`, `//`, comparaciones |
| [03](etapas/etapa_03_control_de_flujo/) | Control de flujo | **Menú interactivo** y un juego | `while`, `if/elif`, `break` |
| [04](etapas/etapa_04_funciones/) | Funciones | Código ordenado en funciones | parámetros, `return`, `main()` |
| [05](etapas/etapa_05_estructuras_de_datos/) | Estructuras de datos | **Mini-Biblia** y favoritos | dict, list, tuple, set |
| [06](etapas/etapa_06_strings/) | Strings | Entiende `"juan 3:16"` y busca palabras | métodos de texto, slicing |
| [07](etapas/etapa_07_manejo_de_errores/) | Manejo de errores | No se cae ante datos malos | `try/except`, excepciones propias |
| [08](etapas/etapa_08_modulos/) | Módulos | Se divide en archivos; versículo del día | `import`, responsabilidad única |
| [09](etapas/etapa_09_poo/) | POO | `Versiculo`, `Biblia`, favoritos y notas | clases, herencia, polimorfismo |
| [10](etapas/etapa_10_archivos/) | Archivos | **Guarda** tus datos; exporta CSV | JSON, `pathlib`, `with` |
| [11](etapas/etapa_11_nivel_intermedio/) | Nivel intermedio | Estadísticas y medición de tiempos | comprensiones, generadores, decoradores |
| [12](etapas/etapa_12_proyecto_final/) | Proyecto final | **Plan de lectura** (v1.0 básica) | integración de todo lo anterior |

### 🟡 Nivel medio — el ecosistema Python

| Etapa | Capítulo | Qué gana el programa | Concepto estrella |
|---|---|---|---|
| [13](etapas/etapa_13_entorno_virtual_y_pip/) | Entorno virtual y pip | Se vuelve un **paquete** profesional | `venv`, `pyproject.toml` |
| [14](etapas/etapa_14_python_avanzado/) | Python avanzado | Código más claro y seguro | type hints, `dataclass`, `lru_cache` |
| [15](etapas/etapa_15_testing/) | Testing | **Pruebas automáticas** | pytest, fixtures, TDD |
| [16](etapas/etapa_16_bases_de_datos/) | Bases de datos | **La Biblia completa** (31,103 versículos) | SQLite, SQL, consultas seguras |
| [17](etapas/etapa_17_web_scraping/) | Web scraping | Devocional extraído de una página HTML | BeautifulSoup |
| [18](etapas/etapa_18_automatizacion/) | Automatización | Exporta a Markdown, respalda, programa tareas | `zipfile`, `datetime` |
| [19](etapas/etapa_19_apis_rest/) | APIs REST | Servidor HTTP y cliente | HTTP, JSON, códigos de estado |
| [20](etapas/etapa_20_django/) | Django | **Sitio web** | vistas, URLs, plantillas |
| [21](etapas/etapa_21_fastapi/) | FastAPI | API moderna con `/docs` | Pydantic, dependencias |

### 🔴 Nivel avanzado — datos, IA y calidad profesional

| Etapa | Capítulo | Qué gana el programa | Concepto estrella |
|---|---|---|---|
| [22](etapas/etapa_22_data_science/) | Data Science | Análisis AT vs. NT con gráficos | pandas, `groupby` |
| [23](etapas/etapa_23_machine_learning/) | Machine Learning | **Versículos parecidos** | TF-IDF, similitud del coseno |
| [24](etapas/etapa_24_inteligencia_artificial/) | Inteligencia Artificial | Asistente de estudio | RAG, prompts |
| [25](etapas/etapa_25_scripts_y_herramientas/) | Scripts y herramientas | **Comandos** (`biblia leer …`) | `argparse`, códigos de salida |
| [26](etapas/etapa_26_regex/) | Regex | Referencias flexibles (`Jn3.16-18`) | expresiones regulares |
| [27](etapas/etapa_27_concurrencia/) | Concurrencia | Compara hilos, procesos y asyncio | GIL, `asyncio` |
| [28](etapas/etapa_28_logging_y_config/) | Logging y configuración | Logs y opciones externas | `logging`, TOML, entorno |
| [29](etapas/etapa_29_proyecto_final_empaquetado/) | Proyecto Biblia (cierre) | Comando `biblia` **instalable** | `pip install -e .` |

### 🚀 Ampliaciones — el programa sigue creciendo

| Etapa | Tema | Qué gana el programa | Concepto estrella |
|---|---|---|---|
| [30](etapas/etapa_30_notas_sqlite/) | Notas personales | Notas y etiquetas que **se editan** | transacciones, migraciones |
| [31](etapas/etapa_31_rendimiento/) | Rendimiento | Búsqueda hasta **miles de veces más rápida** | índice invertido, `cProfile` |
| [32](etapas/etapa_32_calidad_y_entrega/) | Calidad y entrega | CI, linter y Docker | GitHub Actions, `ruff` |

---

## Cinco ideas que se repiten en todo el proyecto

1. **Separar responsabilidades.** Mostrar ≠ calcular ≠ guardar. Por eso pudimos cambiar la mini-Biblia por
   SQLite (Etapa 16) sin tocar el menú, y agregar una web, una API y una CLI sobre la **misma** lógica.
2. **Fallar con claridad.** Excepciones propias, validación y mensajes útiles en vez de errores crípticos.
3. **Probar lo que importa.** Desde la Etapa 15, cada función nueva trae sus pruebas — incluyendo los casos malos.
4. **Medir antes de optimizar.** Las Etapas 27 y 31 *demuestran* con números cuándo algo ayuda y cuándo no.
5. **Los datos reales traen sorpresas.** Marcas `<S>…</S>`, versículos sin texto, un "Hebreos" que rompe una prueba
   que asumía que no existía. Los errores que encontramos al construir esto **están contados en los README**.

## ¿Qué sigue? Ideas para que lo continúes tú

* **Interfaz gráfica o móvil:** una app con `tkinter`, `Flet` o `Kivy` sobre la misma lógica.
* **Plan de lectura anual** (la Biblia en 365 días) con recordatorios usando la Etapa 18.
* **Comparar versiones/idiomas** agregando otra base de datos y una `FuenteBiblia` nueva (Etapa 16).
* **Búsqueda semántica real** con *embeddings* en lugar de TF-IDF (Etapa 23).
* **Desplegar la API** de la Etapa 21 en un servidor y consumirla desde una web.
* **Sincronizar notas** entre dispositivos con la API.
* **Tus propios retos:** cada README termina con 3 ejercicios; intenta resolverlos antes de mirar nada.

---

## Para quien mantiene este material

Las etapas se **generan** a partir de capas (solo lo que cambia en cada etapa), para no mantener 32 copias a mano:

```
_fuente/
├── capas/NN_tema/             ← archivos nuevos o modificados en esa etapa (+ su README.md)
├── construir_etapas.py        ← apila las capas y regenera etapas/
└── verificar_etapas.py        ← ejecuta pruebas (15+) o prueba de humo (01-14) de TODAS las etapas
```

```bash
python _fuente/construir_etapas.py      # regenerar etapas/
python _fuente/verificar_etapas.py      # comprobar que todas funcionan
```

> **Edita siempre `_fuente/capas/`**, nunca `etapas/` (se sobrescribe al regenerar).
> El encabezado de cada archivo indica en qué etapa se modificó por última vez.
