# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 31 — Rendimiento
# ARCHIVO: tests/test_indice.py
# La prueba clave: el índice debe dar los MISMOS resultados que la búsqueda ingenua (el "oráculo").
# =============================================================================

import pytest

from biblia import cli, consulta
from biblia.indice import IndiceInvertido
from biblia.modelos import Biblia
from biblia.referencias import patron_palabra

PEQUENA = Biblia({"Juan": {3: {16: "Dios amó al mundo", 17: "Dios no envió a su Hijo", 18: "el que cree no es condenado"}},
                  "Salmos": {23: {1: "Jehová es mi pastor"}}})


def test_busqueda_de_una_palabra():
    assert [v.referencia for v in IndiceInvertido(PEQUENA).buscar("dios")] == ["Juan 3:16", "Juan 3:17"]


def test_busqueda_de_varias_palabras_es_una_interseccion():
    assert [v.referencia for v in IndiceInvertido(PEQUENA).buscar("Dios Hijo")] == ["Juan 3:17"]


def test_palabra_completa_no_coincide_con_pedazos():
    assert IndiceInvertido(PEQUENA).buscar("mund") == []       # "mundo" no cuenta


def test_ignora_acentos_y_mayusculas():
    assert len(IndiceInvertido(PEQUENA).buscar("AMÓ")) == 1


@pytest.mark.parametrize("consulta_texto", ["amor", "jehová", "vida eterna", "palabra", "inexistentexyz"])
def test_coincide_con_la_busqueda_lineal_en_la_biblia_real(consulta_texto):
    indice = IndiceInvertido(consulta.biblia)
    patrones = [patron_palabra(p) for p in consulta_texto.split()]
    esperado = [v.referencia for v in consulta.biblia if all(p.search(v.texto) for p in patrones)]
    assert [v.referencia for v in indice.buscar(consulta_texto)] == esperado


def test_consulta_vacia(capsys):
    assert IndiceInvertido(PEQUENA).buscar("   ") == []
    assert cli.main(["buscar", "  ", "--exacta"]) == 1
