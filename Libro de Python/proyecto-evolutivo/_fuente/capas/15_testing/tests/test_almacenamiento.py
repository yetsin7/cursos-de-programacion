# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 15 — Testing
# ARCHIVO: tests/test_almacenamiento.py   (pruebas con archivos temporales)
# =============================================================================
#
# Regla de oro: las pruebas NUNCA deben tocar tus datos reales.
# `tmp_path` es una fixture de pytest: una carpeta temporal que se borra sola.

from biblia import almacenamiento
from biblia.marcadores import ColeccionMarcadores, Favorito, Nota
from biblia.modelos import Biblia

BIBLIA = Biblia({"Juan": {3: {16: "Dios amó al mundo"}}})


def test_guardar_y_cargar_ida_y_vuelta(tmp_path):
    ruta = tmp_path / "marcadores.json"
    original = ColeccionMarcadores()
    v = BIBLIA.obtener("Juan", 3, 16)
    original.agregar(Favorito(v))
    original.agregar(Nota(v, "mi nota con ñ"))

    almacenamiento.guardar_marcadores(original, ruta)
    recuperado = almacenamiento.cargar_marcadores(BIBLIA, ruta)

    assert [m.descripcion() for m in recuperado] == [m.descripcion() for m in original]


def test_archivo_inexistente_devuelve_coleccion_vacia(tmp_path):
    assert len(almacenamiento.cargar_marcadores(BIBLIA, tmp_path / "no_existe.json")) == 0


def test_archivo_danado_no_rompe_y_se_respalda(tmp_path, capsys):
    ruta = tmp_path / "marcadores.json"
    ruta.write_text("{esto no es json", encoding="utf-8")
    assert len(almacenamiento.cargar_marcadores(BIBLIA, ruta)) == 0
    assert (tmp_path / "marcadores.dañado.json").exists()


def test_favorito_duplicado_no_se_agrega():
    coleccion = ColeccionMarcadores()
    v = BIBLIA.obtener("Juan", 3, 16)
    assert coleccion.agregar(Favorito(v)) is True
    assert coleccion.agregar(Favorito(v)) is False       # este era un bug real que encontramos
