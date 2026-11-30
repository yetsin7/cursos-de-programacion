# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 26 — Expresiones regulares
# ARCHIVO: tests/test_referencias.py
# =============================================================================

import pytest

from biblia import consulta, referencias
from biblia.errores import ReferenciaInvalida
from biblia.referencias import Referencia, analizar


@pytest.mark.parametrize("texto, esperado", [
    ("Juan 3:16",            Referencia("Juan", 3, 16)),
    ("  juan   3 : 16  ",    Referencia("juan", 3, 16)),
    ("Jn3.16",               Referencia("Jn", 3, 16)),                   # sin espacio, con punto
    ("Juan 3:16-18",         Referencia("Juan", 3, 16, 18)),
    ("Juan 3:16–18",         Referencia("Juan", 3, 16, 18)),             # guion largo
    ("1 Corintios 13:4",     Referencia("1 Corintios", 13, 4)),
    ("1Co 13",               Referencia("1Co", 13)),                     # capítulo completo
    ("Cantares de Salomón 2:1", Referencia("Cantares de Salomón", 2, 1)),
    ("Salmos 119",           Referencia("Salmos", 119)),
])
def test_formas_validas(texto, esperado):
    assert analizar(texto) == esperado


@pytest.mark.parametrize("texto", ["", "Juan", "3:16", "Juan tres", "Juan 3:", "Juan 3:16-", "Juan 1234"])
def test_formas_invalidas(texto):
    with pytest.raises(ReferenciaInvalida):
        analizar(texto)


def test_rango_invertido():
    with pytest.raises(ReferenciaInvalida):
        analizar("Juan 3:18-16")


def test_quitar_marcas_strong():
    assert referencias.quitar_marcas_strong("Porque<S>1063</S> de tal manera<S>3779</S> amó<S>25</S>") == "Porque de tal manera amó"


def test_palabra_completa():
    p = referencias.patron_palabra("amor")
    assert p.search("el amor es sufrido") and not p.search("el clamor de Sodoma")


def test_caracteres_especiales_del_usuario_no_se_interpretan_como_regex():
    patron = referencias.patron_palabra("a.b")
    assert patron.search("xx a.b yy")            # el punto es un punto de verdad...
    assert not patron.search("xx axb yy")        # ...y NO "cualquier carácter"
    referencias.patron_palabra("(")              # sin re.escape esto lanzaría re.error


def test_resolver_variantes_con_la_biblia_real():
    assert len(consulta.resolver("Jn 3:16")) == 1
    assert [v.numero for v in consulta.resolver("juan 3:16-18")] == [16, 17, 18]
    assert len(consulta.resolver("Judas 1")) == 25
