# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 18 — Automatización
# ARCHIVO: tests/test_automatizacion.py
# =============================================================================

import zipfile
from datetime import datetime

import pytest

from biblia import automatizacion as auto
from biblia.errores import BibliaError
from biblia.modelos import Biblia

BIBLIA = Biblia({"1 Corintios": {13: {1: "uno", 2: "dos"}, 14: {1: "tres"}}})


def test_markdown_de_capitulo():
    md = auto.capitulo_a_markdown("Juan", 3, BIBLIA.capitulo("1 Corintios", 13))
    assert md.startswith("# Juan 3")
    assert "**1** uno" in md


def test_exportar_capitulo_crea_archivo_con_nombre_seguro(tmp_path):
    ruta = auto.exportar_capitulo(BIBLIA, "1 Corintios", 13, tmp_path)
    assert ruta == tmp_path / "1_corintios" / "1_corintios_013.md"
    assert "**2** dos" in ruta.read_text(encoding="utf-8")


def test_exportar_libro_crea_un_archivo_por_capitulo(tmp_path):
    assert len(auto.exportar_libro(BIBLIA, "1 Corintios", tmp_path)) == 2


def test_respaldo_zip_contiene_los_datos(tmp_path):
    datos = tmp_path / "datos"
    datos.mkdir()
    (datos / "a.json").write_text("{}", encoding="utf-8")
    zip_ruta = auto.respaldar_datos(datos, tmp_path / "respaldos")
    with zipfile.ZipFile(zip_ruta) as z:
        assert z.namelist() == ["a.json"]


def test_respaldo_sin_datos_falla(tmp_path):
    with pytest.raises(BibliaError):
        auto.respaldar_datos(tmp_path / "no_existe", tmp_path / "r")


def test_limpiar_respaldos_conserva_los_recientes(tmp_path):
    for i in range(1, 6):
        (tmp_path / f"respaldo_2026112{i}_000000.zip").write_bytes(b"")
    borrados = auto.limpiar_respaldos_viejos(tmp_path, conservar=2)
    assert len(borrados) == 3 and len(list(tmp_path.glob("*.zip"))) == 2


@pytest.mark.parametrize("hora, ahora, esperado", [
    ("08:00", datetime(2026, 11, 29, 7, 0), 3600),            # hoy mismo
    ("08:00", datetime(2026, 11, 29, 9, 0), 23 * 3600),       # ya pasó: mañana
])
def test_segundos_hasta(hora, ahora, esperado):
    assert auto.segundos_hasta(hora, ahora) == esperado


def test_correo_tiene_el_versiculo():
    correo = auto.preparar_correo(BIBLIA.obtener("1 Corintios", 13, 1), "amigo@example.com")
    assert "1 Corintios 13:1" in correo["Subject"]
    assert "uno" in correo.get_content()
