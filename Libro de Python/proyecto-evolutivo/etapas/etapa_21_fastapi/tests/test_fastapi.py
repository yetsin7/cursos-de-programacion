# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 21 — FastAPI
# ARCHIVO: tests/test_fastapi.py
# TestClient llama a la API sin servidor. `dependency_overrides` cambia dependencias.
# =============================================================================

import pytest

pytest.importorskip("fastapi")
pytest.importorskip("httpx")

from fastapi.testclient import TestClient

from api_fastapi.app import app, obtener_biblia, obtener_ruta_marcadores
from biblia.modelos import Biblia

BIBLIA = Biblia({"Juan": {3: {16: "Dios amó al mundo", 17: "no envió Dios a su Hijo"}}})


@pytest.fixture
def cliente(tmp_path):
    # Sustituimos las dependencias: Biblia pequeña y archivo temporal (no tocamos datos reales).
    app.dependency_overrides[obtener_biblia] = lambda: BIBLIA
    app.dependency_overrides[obtener_ruta_marcadores] = lambda: tmp_path / "m.json"
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_versiculo(cliente):
    r = cliente.get("/versiculos/Juan/3/16")
    assert r.status_code == 200 and r.json()["referencia"] == "Juan 3:16"


def test_404(cliente):
    assert cliente.get("/versiculos/Juan/9/9").status_code == 404


def test_validacion_automatica_422(cliente):
    assert cliente.get("/versiculos/Juan/abc/16").status_code == 422     # "abc" no es int


def test_buscar_valida_longitud(cliente):
    assert cliente.get("/buscar", params={"q": "ab"}).status_code == 422
    assert len(cliente.get("/buscar", params={"q": "hijo"}).json()) == 1


def test_crud_de_marcadores(cliente):
    cuerpo = {"libro": "Juan", "capitulo": 3, "numero": 16, "tipo": "nota", "nota": "Mi favorito"}
    assert cliente.post("/marcadores", json=cuerpo).status_code == 201
    assert cliente.post("/marcadores", json=cuerpo).status_code == 409          # duplicado
    assert cliente.get("/marcadores").json() == [{"tipo": "Nota", "referencia": "Juan 3:16", "nota": "Mi favorito"}]
    assert cliente.delete("/marcadores/Juan/3/16").status_code == 204
    assert cliente.get("/marcadores").json() == []
    assert cliente.delete("/marcadores/Juan/3/16").status_code == 404


def test_validaciones_del_cuerpo(cliente):
    malo = {"libro": "Juan", "capitulo": 0, "numero": 16}                       # capitulo >= 1
    assert cliente.post("/marcadores", json=malo).status_code == 422
    sin_texto = {"libro": "Juan", "capitulo": 3, "numero": 16, "tipo": "nota"}
    assert cliente.post("/marcadores", json=sin_texto).status_code == 422
    tipo_raro = {"libro": "Juan", "capitulo": 3, "numero": 16, "tipo": "otro"}
    assert cliente.post("/marcadores", json=tipo_raro).status_code == 422


def test_documentacion_openapi_existe(cliente):
    assert "/versiculos/{libro}/{capitulo}/{numero}" in cliente.get("/openapi.json").json()["paths"]
