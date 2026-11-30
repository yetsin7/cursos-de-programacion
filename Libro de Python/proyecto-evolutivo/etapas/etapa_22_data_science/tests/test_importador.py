# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 17 — Web scraping
# ARCHIVO: tests/test_importador.py
# Probamos el scraper con HTML de juguete: rápido, sin internet y repetible.
# =============================================================================

import pytest

pytest.importorskip("bs4")        # si beautifulsoup4 no está instalado, se omiten estas pruebas

from biblia import importador


def test_extrae_los_campos_del_devocional():
    d = importador.devocional_de_ejemplo()
    assert d.titulo == "Descansar en el Pastor"
    assert d.referencia == "Salmos 23:1"
    assert d.versiculo == "Jehová es mi pastor; nada me faltará."
    assert len(d.reflexiones) == 2
    assert d.etiquetas == ["confianza", "paz", "guía"]


def test_pagina_sin_articulo_lanza_error_claro():
    with pytest.raises(importador.ImportadorError):
        importador.analizar("<html><body><p>nada</p></body></html>")
