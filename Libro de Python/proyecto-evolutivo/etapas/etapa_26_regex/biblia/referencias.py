# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 26 — Expresiones regulares
# ARCHIVO: biblia/referencias.py
# Entender referencias como "Juan 3:16-18", "1Co 13", "jn3.16" con UNA expresión regular.
# =============================================================================
#
# Una EXPRESIÓN REGULAR (regex) describe un PATRÓN de texto. Es como un buscador con
# superpoderes: en vez de "la palabra amor", dices "una o más letras, un espacio
# opcional, un número, y quizá dos puntos con otro número".
#
# En la Etapa 6 hicimos esto con rpartition/partition (frágil). Aquí vemos la herramienta correcta.
#
# Cheat-sheet de lo que usaremos:
#   .      cualquier carácter        \d   un dígito             \s   un espacio/tab
#   *      0 o más veces             +    1 o más veces         ?    0 o 1 vez (opcional)
#   {1,3}  de 1 a 3 veces            |    "o"                   ^ $  inicio / fin del texto
#   [abc]  uno de esos caracteres    (…)  grupo                 (?P<nombre>…)  grupo con nombre
#   \b    límite de palabra          (?:…) grupo SIN captura     *?   "perezoso" (toma lo mínimo)
# =============================================================================

from __future__ import annotations

import re
from dataclasses import dataclass

from biblia.errores import ReferenciaInvalida

# re.VERBOSE permite escribir la regex en varias líneas con comentarios (¡mucho más legible!).
_PATRON = re.compile(
    r"""
    ^\s*
    (?P<libro>                              # el nombre del libro:
        (?:[1-3]\s?)?                         #   número opcional ("1", "2", "3") con espacio opcional
        [^\W\d_]+                            #   una palabra (letras, con acentos incluidos)
        (?:\s+[^\W\d_]+)*?                   #   más palabras ("Cantares de Salomón"), lo mínimo posible
    )
    \s*
    (?P<capitulo>\d{1,3})                    # el capítulo (1 a 3 dígitos)
    (?:                                     # parte OPCIONAL: versículo o rango
        \s*[:.,]\s*                          #   separador : . ,
        (?P<desde>\d{1,3})                   #   primer versículo
        (?:\s*[-–]\s*(?P<hasta>\d{1,3}))?    #   rango opcional: -18
    )?
    \s*$
    """,
    re.VERBOSE | re.IGNORECASE,
)


@dataclass(frozen=True)
class Referencia:
    """Resultado de entender una referencia. `desde=None` significa 'capítulo completo'."""
    libro: str
    capitulo: int
    desde: int | None = None
    hasta: int | None = None

    @property
    def es_capitulo(self) -> bool:
        return self.desde is None

    @property
    def es_rango(self) -> bool:
        return self.hasta is not None


def analizar(texto: str) -> Referencia:
    """Convierte texto en Referencia (con el libro SIN resolver: 'jn', 'Juan', '1co').

    Lanza ReferenciaInvalida si no tiene forma de referencia.
    """
    coincidencia = _PATRON.match(texto)
    if coincidencia is None:
        raise ReferenciaInvalida(f"«{texto.strip()}» no parece una referencia. Ejemplos: Juan 3:16, 1Co 13, Sal 23:1-3")
    grupos = coincidencia.groupdict()
    desde = int(grupos["desde"]) if grupos["desde"] else None
    hasta = int(grupos["hasta"]) if grupos["hasta"] else None
    if hasta is not None and hasta < desde:
        raise ReferenciaInvalida(f"Rango invertido: {desde}-{hasta}.")
    return Referencia(grupos["libro"].strip(), int(grupos["capitulo"]), desde, hasta)


# --- Limpieza de marcas Strong (en UNA línea) -----------------------------------------
_STRONG = re.compile(r"<S>\d+</S>")


def quitar_marcas_strong(crudo: str) -> str:
    """'amó<S>25</S> Dios<S>2316</S>' → 'amó Dios'.  (Compáralo con el bucle de la Etapa 16.)"""
    return " ".join(_STRONG.sub("", crudo).split())


# --- Búsqueda por palabra COMPLETA ----------------------------------------------------
def patron_palabra(palabra: str) -> re.Pattern[str]:
    """Regex que encuentra la palabra ENTERA: 'amor' sí, 'clamor' y 'amorreo' no.

    re.escape protege caracteres especiales del usuario (un "." o "(" no deben interpretarse como regex).
    """
    return re.compile(rf"\b{re.escape(palabra)}\b", re.IGNORECASE)
