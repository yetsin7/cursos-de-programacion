# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 23 — Machine Learning
# ARCHIVO: tests/test_similares.py
# =============================================================================

import pytest

pytest.importorskip("sklearn")

from biblia.modelos import Biblia
from biblia.similares import BuscadorSemantico

BIBLIA = Biblia({"Salmos": {23: {1: "Jehová es mi pastor; nada me faltará",
                                  2: "El pastor me hará descansar en delicados pastos"},
                              1: {1: "Bienaventurado el varón que no anduvo en consejo de malos"}},
                 "Juan": {10: {11: "Yo soy el buen pastor; el buen pastor su vida da por las ovejas"},
                          3: {16: "Porque de tal manera amó Dios al mundo que dio a su Hijo"}}})


@pytest.fixture(scope="module")
def buscador():
    return BuscadorSemantico(list(BIBLIA))


def test_los_parecidos_comparten_tema(buscador):
    base = BIBLIA.obtener("Salmos", 23, 1)
    refs = [v.referencia for v, _ in buscador.parecidos_a(base, cuantos=2)]
    assert set(refs) == {"Salmos 23:2", "Juan 10:11"}          # los dos hablan de "pastor"


def test_no_se_recomienda_a_si_mismo(buscador):
    base = BIBLIA.obtener("Salmos", 23, 1)
    assert base not in [v for v, _ in buscador.parecidos_a(base, cuantos=10)]


def test_busqueda_por_frase_libre(buscador):
    mejor, puntaje = buscador.buscar_por_significado("el buen pastor de las ovejas", 1)[0]
    assert mejor.referencia == "Juan 10:11" and 0 < puntaje <= 1


def test_frase_sin_coincidencias_devuelve_vacio(buscador):
    assert buscador.buscar_por_significado("xyzzy qwerty") == []


def test_necesita_al_menos_dos_versiculos():
    with pytest.raises(ValueError):
        BuscadorSemantico([BIBLIA.obtener("Juan", 3, 16)])
