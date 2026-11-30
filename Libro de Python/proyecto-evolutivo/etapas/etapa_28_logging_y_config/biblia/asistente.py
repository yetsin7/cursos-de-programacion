# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 24 — Inteligencia Artificial
# ARCHIVO: biblia/asistente.py
# Un asistente de estudio con la técnica RAG: buscar primero, preguntar después.
# =============================================================================
#
# Un modelo de lenguaje (LLM) como Claude "sabe" mucho, pero puede INVENTAR citas
# bíblicas con total seguridad. La técnica RAG (Retrieval-Augmented Generation) lo evita:
#
#   1) RECUPERAR: con nuestro buscador (Etapa 23) encontramos los versículos relevantes
#      en NUESTRA base de datos (texto verificado).
#   2) AUMENTAR: armamos un prompt que incluye esos versículos como CONTEXTO.
#   3) GENERAR: el modelo responde apoyándose SOLO en ese contexto y citándolo.
#
# El modelo es un parámetro: una función `texto → texto`. Así el programa funciona sin
# internet ni clave (modo "ensayo": solo muestra el prompt), y con una clave real usa Claude.
#
# Para usar Claude:   pip install anthropic     y     export ANTHROPIC_API_KEY="tu-clave"
# (¡Nunca escribas la clave en el código ni la subas a GitHub!)
# =============================================================================

from __future__ import annotations

import os
from collections.abc import Callable

from biblia.errores import BibliaError
from biblia.modelos import Versiculo

Modelo = Callable[[str], str]        # un "modelo" es cualquier función que recibe prompt y devuelve respuesta

INSTRUCCIONES = (
    "Eres un asistente de estudio bíblico. Responde en español, con claridad y respeto.\n"
    "REGLAS: usa SOLO los versículos del CONTEXTO; cita cada uno como (Libro cap:ver); "
    "si el contexto no alcanza para responder, dilo y no inventes citas."
)


class ModeloNoDisponible(BibliaError):
    """No hay clave o librería para usar el modelo real."""


def construir_prompt(pregunta: str, contexto: list[Versiculo]) -> str:
    """Arma el prompt: instrucciones + versículos recuperados + pregunta del usuario."""
    versiculos = "\n".join(f"- ({v.referencia}) {v.texto}" for v in contexto)
    return f"{INSTRUCCIONES}\n\nCONTEXTO:\n{versiculos}\n\nPREGUNTA: {pregunta}\n\nRESPUESTA:"


def modelo_de_ensayo(prompt: str) -> str:
    """Modelo falso: no llama a ninguna IA; devuelve el prompt para que veas qué recibiría."""
    return "[MODO ENSAYO — no se llamó a ninguna IA. Este es el prompt que se enviaría:]\n\n" + prompt


def modelo_claude(prompt: str, nombre: str = "claude-sonnet-5-5") -> str:
    """Llama a Claude con la API de Anthropic (necesita ANTHROPIC_API_KEY)."""
    clave = os.environ.get("ANTHROPIC_API_KEY")
    if not clave:
        raise ModeloNoDisponible("Define la variable de entorno ANTHROPIC_API_KEY.")
    try:
        import anthropic
    except ImportError as error:
        raise ModeloNoDisponible("Instala la librería:  pip install anthropic") from error
    cliente = anthropic.Anthropic(api_key=clave)
    respuesta = cliente.messages.create(
        model=nombre, max_tokens=700,
        messages=[{"role": "user", "content": prompt}],
    )
    return respuesta.content[0].text


def elegir_modelo() -> Modelo:
    """Usa Claude si hay clave; si no, el modo ensayo."""
    return modelo_claude if os.environ.get("ANTHROPIC_API_KEY") else modelo_de_ensayo


class Asistente:
    def __init__(self, buscador, modelo: Modelo | None = None, contexto_max: int = 5) -> None:
        self.buscador = buscador                  # cualquier objeto con buscar_por_significado()
        self.modelo = modelo or elegir_modelo()
        self.contexto_max = contexto_max

    def preguntar(self, pregunta: str) -> tuple[str, list[Versiculo]]:
        """Devuelve (respuesta, versículos usados como contexto)."""
        contexto = [v for v, _ in self.buscador.buscar_por_significado(pregunta, self.contexto_max)]
        if not contexto:
            return "No encontré versículos relacionados con tu pregunta. Intenta con otras palabras.", []
        return self.modelo(construir_prompt(pregunta, contexto)), contexto
