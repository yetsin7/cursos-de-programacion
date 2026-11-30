# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 19 — APIs REST
# ARCHIVO: tests/test_api.py
# Levantamos el servidor de verdad (en un hilo, en un puerto libre) y lo probamos con el cliente.
# =============================================================================

import threading

import pytest

pytest.importorskip("requests")

from biblia.cliente_api import ClienteBiblia, ErrorDeRed
from biblia.errores import BibliaError, VersiculoNoEncontrado
from biblia.modelos import Biblia
from biblia.servidor_http import crear_servidor

BIBLIA = Biblia({"Juan": {3: {16: "Dios amó al mundo", 17: "no envió Dios a su Hijo"}}})


@pytest.fixture(scope="module")
def cliente():
    servidor = crear_servidor(BIBLIA, puerto=0)           # puerto 0 = "elige cualquiera libre"
    puerto = servidor.server_address[1]
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    yield ClienteBiblia(f"http://127.0.0.1:{puerto}", reintentos=0)
    servidor.shutdown()                                   # al terminar las pruebas del módulo
    servidor.server_close()


def test_libros(cliente):
    assert cliente.libros() == ["Juan"]


def test_versiculo(cliente):
    v = cliente.versiculo("Juan", 3, 16)
    assert (v.referencia, v.texto) == ("Juan 3:16", "Dios amó al mundo")


def test_capitulo(cliente):
    assert [v.numero for v in cliente.capitulo("Juan", 3)] == [16, 17]


def test_busqueda(cliente):
    assert [v.numero for v in cliente.buscar("hijo")] == [17]


def test_404_se_traduce_a_excepcion(cliente):
    with pytest.raises(VersiculoNoEncontrado):
        cliente.versiculo("Juan", 99, 1)


def test_400_busqueda_muy_corta(cliente):
    with pytest.raises(BibliaError):
        cliente.buscar("ab")


def test_servidor_apagado_da_error_de_red():
    sin_servidor = ClienteBiblia("http://127.0.0.1:9", tiempo_maximo=0.5, reintentos=0)
    with pytest.raises(ErrorDeRed):
        sin_servidor.libros()
