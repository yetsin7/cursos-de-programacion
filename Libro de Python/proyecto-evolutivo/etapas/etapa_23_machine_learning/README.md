# Etapa 23 — Machine Learning: versículos parecidos

> **Capítulo del libro:** [`23-machine-learning`](../../../23-machine-learning/)
> **Instalar:** `pip install scikit-learn` · **Ejecutar:** `python -m biblia` → opción **16**

## ¿Qué cambió?

Opción **16**: escribe `Juan 3:16` y el programa te dice qué versículos **se parecen** (por contenido, no por
referencia); o escribe una idea libre como `"Dios cuida de mí"` y encuentra versículos relacionados **aunque
no contengan esas palabras exactas**. Es un **recomendador**: la base de buscadores y de asistentes con IA.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Vectorización** | Convertir texto en números que un algoritmo pueda comparar | `TfidfVectorizer` |
| **TF-IDF** | Peso de una palabra: frecuente **en este texto** y rara **en los demás** | `similares.py` |
| **n-gramas** | Secuencias de n palabras (`"vida eterna"`) | `ngram_range=(1, 2)` |
| **Stop words** | Palabras comunes que se ignoran | `stop_words=` |
| **Similitud del coseno** | Qué tan alineados están dos vectores (0 a 1) | `cosine_similarity` |
| **Matriz dispersa** | La mayoría de las celdas son 0; se guarda solo lo que no es 0 | `_matriz` |
| **`fit` / `transform`** | **Aprender** del conjunto de datos / **aplicar** lo aprendido | `__init__` / `buscar_por_significado` |
| **Aprendizaje no supervisado** | Sin respuestas de ejemplo: el algoritmo halla patrones | todo el módulo |
| **Entrenar una vez** | Guardar el modelo y reutilizarlo (carga perezosa con caché) | `_buscador_semantico()` |

## Para entenderlo de verdad

* **El ordenador no entiende palabras: entiende números.** TF-IDF es la forma más simple de pasar de texto a
  números; modelos modernos (*embeddings*) capturan **significado** (saben que "temor" y "miedo" se parecen),
  TF-IDF solo captura **vocabulario compartido**. Es buen punto de partida y muy rápido.
* **TF-IDF en una frase:** una palabra es importante si **abunda aquí y escasea allá**. "de" aparece en todos los
  versículos → peso casi 0. "pastor" aparece en pocos → peso alto.
* **`fit` solo con tus datos; `transform` para todo lo nuevo.** Si volvieras a hacer `fit` con la consulta
  del usuario, cambiarías el vocabulario del modelo. Es un error muy común que causa resultados incoherentes.
* **Reutilizamos nuestro código:** el vectorizador usa `util.normalizar` (Etapa 6) y `PALABRAS_VACIAS` (Etapa 11).
  Un buen diseño hace que las piezas viejas sirvan para problemas nuevos.
* **Límites honestos:** un resultado "parecido" no es "teológicamente equivalente". Es una **ayuda para
  descubrir**, no una autoridad.

## Practica

1. Prueba `Juan 3:16`, `Salmos 23:1` y `1 Corintios 13:4`. ¿Los resultados te parecen razonables?
2. Cambia `ngram_range=(1, 2)` por `(1, 1)` y compara los resultados.
3. Calcula la similitud entre **todos** los pares de versículos de Salmos 23 y muestra el par más parecido.

## ¿Qué agregamos en la Etapa 24?

**Inteligencia Artificial:** usaremos este buscador como el "cerebro de memoria" de un **asistente con IA**
(técnica RAG): recupera versículos reales y pide a un modelo de lenguaje que responda **solo con ellos**.
