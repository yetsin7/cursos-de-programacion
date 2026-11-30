# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: tests/conftest.py
# conftest.py lo lee pytest automáticamente: aquí van fixtures compartidas por todas las pruebas.
# =============================================================================

import pytest


@pytest.fixture(autouse=True)          # autouse=True → se aplica a TODAS las pruebas sin pedirla
def logs_en_carpeta_temporal(tmp_path, monkeypatch):
    """Las pruebas NO deben escribir en tu carpeta logs/ real."""
    monkeypatch.setenv("BIBLIA_ARCHIVO_LOG", str(tmp_path / "pruebas.log"))
