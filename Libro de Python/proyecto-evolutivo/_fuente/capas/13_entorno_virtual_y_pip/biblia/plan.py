# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
# ARCHIVO: plan.py
# Plan de lectura: recorre los capítulos de la mini-Biblia y recuerda tu avance.
# =============================================================================
#
# Esta clase integra TODO lo del nivel básico:
#   variables y operadores (porcentaje) · if/while/for · funciones · diccionarios y sets
#   strings (barra de progreso) · errores propios · módulos · clases · archivos JSON
# =============================================================================

import json
from datetime import date
from pathlib import Path

from biblia.errores import BibliaError

# biblia/<este archivo> → sube dos niveles hasta la carpeta del proyecto.
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

ARCHIVO_PLAN = RAIZ_PROYECTO / "datos_usuario" / "plan.json"


class PlanYaTerminado(BibliaError):
    """Ya leíste todo el plan."""


class PlanDeLectura:
    """Una lista ordenada de capítulos y el registro de cuáles ya leíste."""

    def __init__(self, nombre, capitulos):
        self.nombre = nombre
        self.capitulos = list(capitulos)         # [(libro, capitulo), ...] en orden
        self.leidos = {}                         # {"Juan 3": "2026-11-29"}  → fecha de lectura

    @staticmethod
    def _clave(libro, capitulo):
        return f"{libro} {capitulo}"

    @classmethod
    def desde_biblia(cls, nombre, biblia):
        """Constructor alternativo: arma el plan con todos los capítulos de la Biblia dada.

        @classmethod recibe la CLASE (cls) en vez de un objeto: sirve para "fábricas".
        """
        vistos = dict.fromkeys((v.libro, v.capitulo) for v in biblia)   # sin repetir, en orden
        return cls(nombre, vistos)

    # --- Estado ---------------------------------------------------------------
    def esta_leido(self, libro, capitulo):
        return self._clave(libro, capitulo) in self.leidos

    def marcar_leido(self, libro, capitulo):
        if (libro, capitulo) not in self.capitulos:
            raise BibliaError(f"{libro} {capitulo} no forma parte de este plan.")
        self.leidos[self._clave(libro, capitulo)] = date.today().isoformat()

    def siguiente(self):
        """El primer capítulo sin leer."""
        for libro, capitulo in self.capitulos:
            if not self.esta_leido(libro, capitulo):
                return libro, capitulo
        raise PlanYaTerminado("¡Terminaste el plan completo! 🎉")

    @property
    def porcentaje(self):
        return len(self.leidos) / len(self.capitulos) * 100 if self.capitulos else 0

    def barra(self, ancho=30):
        """Texto tipo [██████░░░░] 60%."""
        llenos = round(ancho * self.porcentaje / 100)
        return f"[{'█' * llenos}{'░' * (ancho - llenos)}] {self.porcentaje:.0f}%"

    # --- Persistencia (igual idea que en la Etapa 10) -------------------------
    def guardar(self, ruta=ARCHIVO_PLAN):
        ruta.parent.mkdir(parents=True, exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump({"leidos": self.leidos}, f, ensure_ascii=False, indent=2)

    def cargar(self, ruta=ARCHIVO_PLAN):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                self.leidos = json.load(f).get("leidos", {})
        except (FileNotFoundError, json.JSONDecodeError):
            self.leidos = {}
