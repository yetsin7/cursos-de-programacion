# Etapa 22 — Data Science: la Biblia como datos

> **Capítulo del libro:** [`22-data-science`](../../../22-data-science/)
> **Instalar:** `pip install pandas matplotlib numpy` · **Ejecutar:** `python -m biblia` → opción **15**

## ¿Qué cambió?

Nuevo módulo `biblia/analisis.py` y la opción **15**: convierte los 31,103 versículos en una **tabla de pandas**
y responde preguntas como *¿en qué se diferencian el Antiguo y el Nuevo Testamento?* o *¿qué palabras se repiten más?*.
Además genera un **gráfico** (`exportaciones/versiculos_por_libro.png`).

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **DataFrame** | Tabla con filas y columnas con nombre | `a_dataframe()` |
| **Series** | Una columna (o un vector con etiquetas) | `palabras_frecuentes()` |
| **Operaciones vectorizadas** | Una operación sobre toda la columna, sin bucles | `df["texto"].str.split().str.len()` |
| **`numpy.where`** | `if/else` vectorizado | columna `testamento` |
| **Filtro booleano** | `df[df["testamento"] == "Nuevo"]` | `palabras_frecuentes()` |
| **`groupby` + `agg`** | Agrupar y resumir: contar, sumar, promediar | `resumen_por_libro()` |
| **Promedio vs. mediana** | La mediana ignora valores extremos | `comparar_testamentos()` |
| **`value_counts()`** | Contar cuántas veces aparece cada valor | `palabras_frecuentes()` |
| **matplotlib** | Gráficos; `Agg` guarda a archivo sin abrir ventanas | `graficar_libros()` |
| **EDA** | *Exploratory Data Analysis*: explorar antes de concluir | todo el módulo |

## Para entenderlo de verdad

* **Vectorizar es pensar distinto.** En vez de "para cada versículo, cuenta sus palabras" (un bucle como en la
  Etapa 11), se escribe "cuenta las palabras de **toda la columna**". pandas lo ejecuta en código compilado:
  suele ser 10 a 100 veces más rápido y más corto.
* **`groupby` = dividir, aplicar, combinar.** Divide la tabla por libro, calcula algo en cada grupo y junta los
  resultados. Es el equivalente de `GROUP BY` en SQL (Etapa 16): **mismas ideas, otra herramienta**.
* **Datos reales traen sorpresas.** El promedio de palabras por versículo cambia según incluyas o no versículos
  muy cortos (como "Jesús lloró."). Por eso se compara con la **mediana**.
* **Un análisis honesto** dice qué mide y qué no. "La palabra más usada es *Jehová*" es un hecho de **esta
  traducción** (Reina-Valera 1960), no necesariamente del texto original.
* **Pruebas con datos de juguete:** probamos con 41 versículos inventados cuyos resultados conocemos de antemano.
  Si el código funciona con datos que **puedes verificar a mano**, puedes confiar en él con 31,103 filas.

## Practica

1. Calcula el libro con el promedio de palabras por versículo **más alto** (`resumen.nlargest(1, "promedio")`).
2. Agrega una columna `es_pregunta` (`df["texto"].str.contains("¿")`) y cuenta cuántas preguntas hay por libro.
3. Haz un gráfico de líneas con los versículos por capítulo de Salmos.

## ¿Qué agregamos en la Etapa 23?

**Machine Learning:** con `scikit-learn` buscaremos **versículos parecidos** a uno dado usando TF-IDF
y similitud del coseno: ¡un recomendador!
