# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 31 — Rendimiento: medir, entender y optimizar
# ARCHIVO: biblia/indice.py
# Un ÍNDICE INVERTIDO: la estructura de datos detrás de los buscadores.
# =============================================================================
#
# Hasta ahora buscar "amor" recorre los 31,103 versículos uno por uno (búsqueda lineal, O(n)).
# Un índice invertido se construye UNA vez y luego responde casi al instante:
#
#     "amor"  →  {posiciones de los versículos donde aparece}
#     "dios"  →  {posiciones de los versículos donde aparece}
#
# Buscar "amor dios" (las dos a la vez) es solo la INTERSECCIÓN de dos conjuntos.
#
# Regla de oro de la optimización: 1) MIDE  2) cambia UNA cosa  3) vuelve a medir.
# =============================================================================

from __future__ import annotations

import re
from collections import defaultdict

from biblia import utilidades as util
from biblia.modelos import FuenteBiblia, Versiculo

_PALABRA = re.compile(r"[^\W\d_]+")           # secuencias de letras (con acentos)


def palabras(texto: str) -> list[str]:
    return _PALABRA.findall(util.normalizar(texto))


class IndiceInvertido:
    def __init__(self, biblia: FuenteBiblia) -> None:
        self._versiculos: list[Versiculo] = []
        self._indice: dict[str, set[int]] = defaultdict(set)    # palabra → posiciones de versículos
        for posicion, v in enumerate(biblia):
            self._versiculos.append(v)
            for palabra in set(palabras(v.texto)):               # set(): cada palabra una vez por versículo
                self._indice[palabra].add(posicion)

    def __len__(self) -> int:
        return len(self._versiculos)

    @property
    def vocabulario(self) -> int:
        return len(self._indice)

    def buscar(self, consulta: str) -> list[Versiculo]:
        """Versículos que contienen TODAS las palabras de la consulta (palabras completas)."""
        terminos = palabras(consulta)
        if not terminos:
            return []
        # Empezamos por la palabra MÁS RARA (menos resultados): así la intersección es más barata.
        conjuntos = sorted((self._indice.get(t, set()) for t in terminos), key=len)
        ids = set.intersection(*conjuntos) if conjuntos[0] else set()
        return [self._versiculos[i] for i in sorted(ids)]        # sorted: orden bíblico

    def mas_frecuentes(self, cuantas: int = 10) -> list[tuple[str, int]]:
        todas = ((p, len(ids)) for p, ids in self._indice.items() if len(p) > 3)
        return sorted(todas, key=lambda par: par[1], reverse=True)[:cuantas]
