# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 16 — Bases de datos
# ARCHIVO: tests/test_repositorio.py
# Probamos el repositorio SQLite con una base de datos de juguete creada al vuelo.
# =============================================================================

import sqlite3

import pytest

from biblia.errores import VersiculoNoEncontrado
from biblia.repositorio import RepositorioSQLite, limpiar_texto


@pytest.fixture
def repo(tmp_path):
    ruta = tmp_path / "prueba.sqlite3"
    con = sqlite3.connect(ruta)
    con.executescript("""
        CREATE TABLE books (book_color TEXT, book_number NUMERIC, short_name TEXT, long_name TEXT);
        CREATE TABLE verses (book_number NUMERIC, chapter NUMERIC, verse NUMERIC, text TEXT);
        INSERT INTO books VALUES ('#fff', 500, 'Jn', 'Juan');
        INSERT INTO verses VALUES (500, 3, 16, 'Porque<S>1063</S> de tal manera amó<S>25</S> Dios<S>2316</S>');
        INSERT INTO verses VALUES (500, 3, 17, 'Porque no envió Dios a su Hijo');
    """)
    con.commit()
    con.close()
    return RepositorioSQLite(ruta)


def test_limpia_marcas_strong():
    assert limpiar_texto("amó<S>25</S> Dios<S>2316</S>") == "amó Dios"


def test_obtener_devuelve_texto_limpio(repo):
    assert repo.obtener("Juan", 3, 16).texto == "Porque de tal manera amó Dios"


def test_busqueda_ignora_acentos_y_marcas(repo):
    assert [v.referencia for v in repo.buscar("AMO")] == ["Juan 3:16"]


def test_parametros_evitan_inyeccion_sql(repo):
    # Un "nombre de libro" malicioso solo es un libro que no existe, no ejecuta SQL.
    with pytest.raises(VersiculoNoEncontrado):
        repo.obtener("Juan'; DROP TABLE verses; --", 3, 16)
    assert len(repo) == 2


def test_rango_y_conteo(repo):
    assert [v.numero for v in repo.rango("Juan", 3, 16, 17)] == [16, 17]
    assert repo.contar_por_libro() == {"Juan": 2}


def test_abreviaturas(repo):
    assert repo.abreviaturas()["jn"] == "Juan"


def test_se_puede_usar_desde_varios_hilos(repo):
    """Regresión: un servidor web consulta desde hilos distintos al que creó el repositorio."""
    import threading

    resultados = []
    hilos = [threading.Thread(target=lambda: resultados.append(repo.obtener("Juan", 3, 16).numero))
             for _ in range(4)]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()
    assert resultados == [16, 16, 16, 16]
