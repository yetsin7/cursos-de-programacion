# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 29 — Empaquetado y cierre
# ARCHIVO: tests/test_empaquetado.py
# =============================================================================

import importlib.metadata as meta
import os
import subprocess
import sys

import pytest

import biblia


def test_la_version_existe_y_tiene_formato_semantico():
    partes = biblia.__version__.split(".")
    assert len(partes) == 3 and all(p.isdigit() for p in partes)


def test_la_etapa_coincide_con_la_version():
    assert biblia.__version__ == f"0.{biblia.ETAPA}.0"


def test_se_puede_ejecutar_como_modulo():
    resultado = subprocess.run([sys.executable, "-m", "biblia", "--version"], capture_output=True, text=True)
    assert resultado.returncode == 0 and biblia.__version__ in resultado.stdout


def test_variable_BIBLIA_BD_tiene_prioridad(tmp_path, monkeypatch):
    from biblia.repositorio import buscar_archivo_bd
    falsa = tmp_path / "otra.sqlite3"
    monkeypatch.setenv("BIBLIA_BD", str(falsa))
    assert buscar_archivo_bd() == falsa


def test_comando_instalado_si_el_proyecto_esta_instalado():
    try:
        meta.version("mi-biblia-python")
    except meta.PackageNotFoundError:
        pytest.skip("El proyecto no está instalado (pip install -e .)")
    assert any(e.name == "biblia" for e in meta.entry_points(group="console_scripts"))
