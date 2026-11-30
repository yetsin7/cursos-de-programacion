# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 24 — Inteligencia Artificial
# ARCHIVO: tests/test_asistente.py
# Probamos el asistente SIN llamar a ninguna IA: el modelo es una función que sustituimos.
# =============================================================================

from biblia.asistente import Asistente, construir_prompt, modelo_de_ensayo
from biblia.modelos import Biblia

BIBLIA = Biblia({"Juan": {14: {27: "La paz os dejo, mi paz os doy"}, 3: {16: "Porque de tal manera amó Dios"}}})


class BuscadorFalso:
    """Un "doble de prueba": devuelve resultados fijos, sin machine learning."""
    def __init__(self, resultados):
        self.resultados = resultados

    def buscar_por_significado(self, frase, cuantos=5):
        return [(v, 1.0) for v in self.resultados[:cuantos]]


def test_el_prompt_incluye_contexto_y_pregunta():
    p = construir_prompt("¿Qué es la paz?", [BIBLIA.obtener("Juan", 14, 27)])
    assert "(Juan 14:27) La paz os dejo" in p and "PREGUNTA: ¿Qué es la paz?" in p
    assert "no inventes" in p                       # la regla anti-invenciones viaja en el prompt


def test_asistente_pasa_el_prompt_al_modelo_y_devuelve_el_contexto():
    recibido = []
    def modelo(prompt):
        recibido.append(prompt)
        return "respuesta simulada"

    asistente = Asistente(BuscadorFalso([BIBLIA.obtener("Juan", 14, 27)]), modelo)
    respuesta, contexto = asistente.preguntar("¿paz?")
    assert respuesta == "respuesta simulada"
    assert [v.referencia for v in contexto] == ["Juan 14:27"] and "Juan 14:27" in recibido[0]


def test_sin_contexto_no_llama_al_modelo():
    llamadas = []
    asistente = Asistente(BuscadorFalso([]), lambda p: llamadas.append(p) or "x")
    respuesta, contexto = asistente.preguntar("tema inexistente")
    assert contexto == [] and llamadas == [] and "No encontré" in respuesta


def test_modo_ensayo_devuelve_el_prompt():
    assert "MODO ENSAYO" in modelo_de_ensayo("hola")
