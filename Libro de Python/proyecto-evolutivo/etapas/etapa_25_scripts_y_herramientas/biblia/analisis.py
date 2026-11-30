# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 22 — Data Science
# ARCHIVO: biblia/analisis.py
# Analiza la Biblia como DATOS con pandas, numpy y matplotlib.
# =============================================================================
#
# Instalar:   pip install pandas matplotlib numpy
#
# La idea central de pandas: una TABLA (DataFrame) donde cada fila es un versículo y
# cada columna un dato (libro, capítulo, texto...). Con ella se pregunta cosas como
# "¿qué libro tiene los versículos más largos?" SIN escribir bucles.
# =============================================================================

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from biblia.estadisticas import PALABRAS_VACIAS, palabras_de
from biblia.modelos import FuenteBiblia

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

NUM_LIBROS_AT = 39          # los primeros 39 libros son del Antiguo Testamento


def a_dataframe(biblia: FuenteBiblia) -> pd.DataFrame:
    """Convierte la Biblia en una tabla. Cada fila = un versículo."""
    orden = {libro: i for i, libro in enumerate(biblia.libros())}
    filas = [
        {"libro": v.libro, "orden_libro": orden.get(v.libro, 0), "capitulo": v.capitulo,
         "numero": v.numero, "texto": v.texto}
        for v in biblia
    ]
    df = pd.DataFrame(filas)
    # Columnas DERIVADAS: se calculan para todas las filas a la vez ("vectorización").
    df["palabras"] = df["texto"].str.split().str.len()
    df["testamento"] = np.where(df["orden_libro"] < NUM_LIBROS_AT, "Antiguo", "Nuevo")
    return df


def resumen_por_libro(df: pd.DataFrame) -> pd.DataFrame:
    """Versículos, palabras totales y promedio de palabras por versículo, por libro."""
    resumen = (
        df.groupby(["orden_libro", "libro"])                     # agrupar: una fila por libro
          .agg(versiculos=("texto", "size"),                     # contar
               palabras=("palabras", "sum"),                     # sumar
               promedio=("palabras", "mean"))                    # promediar
          .round({"promedio": 1})
          .reset_index()
          .sort_values("orden_libro")
          .drop(columns="orden_libro")
          .reset_index(drop=True)
    )
    return resumen


def comparar_testamentos(df: pd.DataFrame) -> pd.DataFrame:
    """Antiguo vs. Nuevo Testamento en una tabla de 2 filas."""
    return df.groupby("testamento").agg(
        versiculos=("texto", "size"),
        palabras=("palabras", "sum"),
        promedio=("palabras", "mean"),
        mediana=("palabras", "median"),          # la mediana resiste valores extremos mejor que el promedio
    ).round(1)


def palabras_frecuentes(df: pd.DataFrame, testamento: str | None = None, top: int = 10) -> pd.Series:
    """Las palabras más usadas (sin las vacías), opcionalmente de un solo testamento."""
    datos = df if testamento is None else df[df["testamento"] == testamento]     # filtro booleano
    todas = pd.Series([p for t in datos["texto"] for p in palabras_de(t)])
    todas = todas[(~todas.isin(PALABRAS_VACIAS)) & (todas.str.len() > 3)]
    return todas.value_counts().head(top)


def graficar_libros(resumen: pd.DataFrame, destino: Path | None = None, top: int = 15) -> Path:
    """Guarda un gráfico de barras con los libros que más versículos tienen."""
    import matplotlib
    matplotlib.use("Agg")                        # modo "sin ventana": guarda archivos, no abre pantallas
    import matplotlib.pyplot as plt

    destino = destino or RAIZ_PROYECTO / "exportaciones" / "versiculos_por_libro.png"
    destino.parent.mkdir(parents=True, exist_ok=True)
    mayores = resumen.nlargest(top, "versiculos").sort_values("versiculos")
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(mayores["libro"], mayores["versiculos"], color="#3b6ea5")
    ax.set_title(f"Los {top} libros con más versículos")
    ax.set_xlabel("Versículos")
    fig.tight_layout()
    fig.savefig(destino, dpi=120)
    plt.close(fig)                               # libera memoria
    return destino
