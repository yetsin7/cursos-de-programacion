# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 20 — Django
# ARCHIVO: tests/test_django.py
# El cliente de pruebas de Django simula un navegador sin levantar ningún servidor.
# =============================================================================

import pytest

pytest.importorskip("django")

from django.test import Client


@pytest.fixture(scope="module")
def navegador():
    import web_django.app_django  # noqa: F401  (importarlo CONFIGURA Django: no es un import "sin usar")
    return Client()


def test_inicio_muestra_titulo_y_libros(navegador):
    r = navegador.get("/")
    assert r.status_code == 200
    assert "Mi Biblia en Python" in r.content.decode()


def test_capitulo(navegador):
    r = navegador.get("/leer/Juan/3/")
    assert r.status_code == 200
    assert "amó Dios al mundo" in r.content.decode()


def test_capitulo_inexistente_da_404(navegador):
    assert navegador.get("/leer/Juan/99/").status_code == 404


def test_url_con_capitulo_no_numerico_da_404(navegador):
    assert navegador.get("/leer/Juan/abc/").status_code == 404      # <int:capitulo> lo rechaza


def test_busqueda(navegador):
    r = navegador.get("/buscar/", {"q": "pastor"})
    assert "resultado(s)" in r.content.decode()


def test_busqueda_muy_corta(navegador):
    assert "al menos 3 letras" in navegador.get("/buscar/", {"q": "ab"}).content.decode()


def test_html_se_escapa_automaticamente(navegador):
    """Django escapa el HTML de las plantillas: protege contra XSS."""
    r = navegador.get("/buscar/", {"q": "<script>alert(1)</script>"})
    assert "<script>alert(1)</script>" not in r.content.decode()
