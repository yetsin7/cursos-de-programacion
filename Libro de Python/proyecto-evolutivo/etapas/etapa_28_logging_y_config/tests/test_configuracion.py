# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: tests/test_configuracion.py
# =============================================================================

import logging
from pathlib import Path

import pytest

from biblia import configuracion, registro
from biblia.configuracion import ConfiguracionInvalida


def test_valores_por_defecto(tmp_path):
    c = configuracion.cargar(tmp_path / "no_existe.toml", entorno={})
    assert (c.nivel_log, c.max_resultados) == ("WARNING", 15)


def test_el_archivo_toml_sobrescribe_los_defaults(tmp_path):
    ruta = tmp_path / "c.toml"
    ruta.write_text('[biblia]\nnivel_log = "INFO"\nmax_resultados = 30\n', encoding="utf-8")
    c = configuracion.cargar(ruta, entorno={})
    assert (c.nivel_log, c.max_resultados) == ("INFO", 30)


def test_las_variables_de_entorno_ganan_al_archivo(tmp_path):
    ruta = tmp_path / "c.toml"
    ruta.write_text('[biblia]\nmax_resultados = 30\n', encoding="utf-8")
    c = configuracion.cargar(ruta, entorno={"BIBLIA_MAX_RESULTADOS": "99"})   # el entorno es TEXTO
    assert c.max_resultados == 99


@pytest.mark.parametrize("entorno", [{"BIBLIA_NIVEL_LOG": "CHISME"}, {"BIBLIA_MAX_RESULTADOS": "muchos"},
                                     {"BIBLIA_MAX_RESULTADOS": "0"}])
def test_valores_invalidos_se_rechazan(tmp_path, entorno):
    with pytest.raises(ConfiguracionInvalida):
        configuracion.cargar(tmp_path / "x.toml", entorno=entorno)


def test_toml_mal_escrito_da_error_claro(tmp_path):
    ruta = tmp_path / "c.toml"
    ruta.write_text("[biblia\nmax = ", encoding="utf-8")
    with pytest.raises(ConfiguracionInvalida, match="sintaxis"):
        configuracion.cargar(ruta, entorno={})


def test_opciones_desconocidas_se_detectan(tmp_path):
    ruta = tmp_path / "c.toml"
    ruta.write_text('[biblia]\nmax_resultdos = 5\n', encoding="utf-8")          # typo a propósito
    with pytest.raises(ConfiguracionInvalida, match="desconocidas"):
        configuracion.cargar(ruta, entorno={})


def test_el_log_escribe_en_archivo_segun_el_nivel(tmp_path):
    config = configuracion.Configuracion(nivel_log="INFO", archivo_log=tmp_path / "logs" / "t.log")
    registro.configurar(config)
    log = logging.getLogger("biblia.prueba")
    log.debug("no debe aparecer")
    log.info("sí debe aparecer")
    for h in logging.getLogger("biblia").handlers:
        h.flush()
    contenido = (tmp_path / "logs" / "t.log").read_text(encoding="utf-8")
    assert "sí debe aparecer" in contenido and "no debe aparecer" not in contenido
    registro.configurar(configuracion.Configuracion(archivo_log=tmp_path / "otro.log"))    # soltar el archivo


def test_reconfigurar_no_duplica_handlers(tmp_path):
    for _ in range(3):
        registro.configurar(configuracion.Configuracion(archivo_log=tmp_path / "x.log"))
    assert len(logging.getLogger("biblia").handlers) == 2
