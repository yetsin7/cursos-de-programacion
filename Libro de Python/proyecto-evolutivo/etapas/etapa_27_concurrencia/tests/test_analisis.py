# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 22 — Data Science
# ARCHIVO: tests/test_analisis.py
# =============================================================================

import pytest

pd = pytest.importorskip("pandas")
pytest.importorskip("matplotlib")

from biblia import analisis
from biblia.modelos import Biblia

# 40 "libros" de relleno para que el límite AT/NT (39) tenga sentido.
DATOS = {f"Libro{i:02d}": {1: {1: "uno dos tres"}} for i in range(39)}
DATOS["Mateo"] = {1: {1: "amor amor gracia verdad", 2: "amor y paz"}}
BIBLIA = Biblia(DATOS)


@pytest.fixture
def df():
    return analisis.a_dataframe(BIBLIA)


def test_dataframe_tiene_una_fila_por_versiculo(df):
    assert len(df) == 41
    assert {"libro", "texto", "palabras", "testamento"} <= set(df.columns)


def test_columnas_derivadas(df):
    fila = df[(df["libro"] == "Mateo") & (df["numero"] == 1)].iloc[0]
    assert fila["palabras"] == 4 and fila["testamento"] == "Nuevo"


def test_comparar_testamentos(df):
    t = analisis.comparar_testamentos(df)
    assert t.loc["Antiguo", "versiculos"] == 39 and t.loc["Nuevo", "versiculos"] == 2


def test_palabra_mas_frecuente_del_nt(df):
    assert analisis.palabras_frecuentes(df, "Nuevo", top=1).index[0] == "amor"


def test_resumen_por_libro_conserva_el_orden_de_la_biblia(df):
    assert analisis.resumen_por_libro(df)["libro"].iloc[-1] == "Mateo"


def test_grafico_se_guarda(df, tmp_path):
    ruta = analisis.graficar_libros(analisis.resumen_por_libro(df), tmp_path / "g.png")
    assert ruta.exists() and ruta.stat().st_size > 1000
