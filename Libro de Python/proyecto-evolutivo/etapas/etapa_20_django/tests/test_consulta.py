# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 15 — Testing
# ARCHIVO: tests/test_consulta.py   (estilo pytest: más corto y legible)
# =============================================================================
#
# pytest es una librería externa (pip install pytest). Se escribe con funciones
# simples y el `assert` normal de Python. Ejecutar:     python -m pytest -v
#
# Sin pytest también puedes correr estas pruebas con unittest SOLO SI las
# escribes como clases; aquí mostramos el estilo pytest a propósito para compararlos.

import pytest

from biblia import consulta
from biblia.errores import ReferenciaInvalida, VersiculoNoEncontrado


def test_parsea_referencia_simple():
    assert consulta.parsear_referencia("juan 3:16") == ("Juan", 3, 16)


def test_parsea_con_espacios_y_mayusculas():
    assert consulta.parsear_referencia("  SALMOS 23:1 ") == ("Salmos", 23, 1)


# parametrize: la MISMA prueba con muchos datos (cada fila es un caso).
@pytest.mark.parametrize("texto", ["hola", "juan", "juan 3", "juan tres:dieciseis", ""])
def test_referencias_mal_escritas_lanzan_error(texto):
    with pytest.raises(ReferenciaInvalida):           # esperamos que LANCE este error
        consulta.parsear_referencia(texto)


def test_libro_inexistente():
    with pytest.raises(VersiculoNoEncontrado):
        consulta.parsear_referencia("Narnia 1:1")


def test_versiculo_del_dia_es_estable_en_el_mismo_dia():
    assert consulta.versiculo_del_dia() == consulta.versiculo_del_dia()
