# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 15 — Testing
# ARCHIVO: tests/test_modelos.py   (pytest con "fixtures")
# =============================================================================
#
# Una FIXTURE es un dato/objeto de preparación que pytest entrega a las pruebas
# que lo piden por nombre. Así no repetimos el "Arrange" en cada prueba.

import pytest

from biblia.errores import VersiculoNoEncontrado
from biblia.modelos import Biblia, Versiculo

DATOS_DE_PRUEBA = {
    "Juan": {3: {15: "texto 15", 16: "Dios amó al mundo", 17: "texto 17", 18: "texto 18"}},
    "Salmos": {23: {1: "Jehová es mi pastor"}},
}


@pytest.fixture
def biblia():
    """Una Biblia pequeña y CONOCIDA: las pruebas no dependen de los datos reales."""
    return Biblia(DATOS_DE_PRUEBA)


def test_cuenta_versiculos(biblia):
    assert len(biblia) == 5


def test_obtener(biblia):
    assert biblia.obtener("Juan", 3, 16).texto == "Dios amó al mundo"


def test_obtener_inexistente(biblia):
    with pytest.raises(VersiculoNoEncontrado):
        biblia.obtener("Juan", 99, 1)


def test_buscar_ignora_acentos(biblia):
    assert [v.referencia for v in biblia.buscar("AMO")] == ["Juan 3:16"]


def test_dataclass_igualdad_por_ubicacion():
    assert Versiculo("Juan", 3, 16, "a") == Versiculo("Juan", 3, 16, "b")


# --- TDD: estas pruebas se escribieron ANTES que Biblia.rango() ----------------
def test_rango_incluye_extremos(biblia):
    assert [v.numero for v in biblia.rango("Juan", 3, 16, 18)] == [16, 17, 18]


def test_rango_invertido_falla(biblia):
    with pytest.raises(VersiculoNoEncontrado):
        biblia.rango("Juan", 3, 18, 16)


def test_buscar_perezoso_respeta_limite(biblia):
    assert len(list(biblia.buscar_perezoso("texto", limite=2))) == 2
