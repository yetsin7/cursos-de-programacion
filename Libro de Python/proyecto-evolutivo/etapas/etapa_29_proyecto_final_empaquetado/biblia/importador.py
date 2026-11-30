# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 17 — Web scraping
# ARCHIVO: biblia/importador.py
# Extrae un "devocional del día" desde una página HTML.
# =============================================================================
#
# WEB SCRAPING = leer una página web con un programa y extraer solo los datos que
# nos interesan. Tres pasos:  1) obtener el HTML  2) analizarlo  3) sacar los datos.
#
# Para que el ejemplo funcione SIEMPRE (sin internet y sin depender de que una
# página cambie), analizamos un HTML guardado en datos_ejemplo/. La función
# `descargar()` muestra cómo se obtendría el HTML de una página real.
#
# Necesita:   pip install beautifulsoup4 requests
# =============================================================================

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from biblia.errores import BibliaError

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
HTML_EJEMPLO = RAIZ_PROYECTO / "datos_ejemplo" / "devocional.html"


class ImportadorError(BibliaError):
    """No se pudo obtener o entender la página."""


@dataclass
class Devocional:
    titulo: str
    fecha: str
    referencia: str
    versiculo: str
    reflexiones: list[str] = field(default_factory=list)
    etiquetas: list[str] = field(default_factory=list)


def descargar(url: str, tiempo_maximo: float = 10.0) -> str:
    """Obtiene el HTML de una URL. (No se usa en las pruebas: requiere internet.)

    Buenas prácticas al hacer scraping de sitios reales:
      - Revisa los términos de uso y el archivo /robots.txt del sitio.
      - Pon un tiempo máximo (timeout) para no quedarte esperando.
      - No hagas demasiadas peticiones seguidas: respeta al servidor.
    """
    try:
        import requests
    except ImportError as error:
        raise ImportadorError("Instala requests:  pip install requests") from error
    try:
        respuesta = requests.get(url, timeout=tiempo_maximo,
                                 headers={"User-Agent": "mi-biblia-python (proyecto educativo)"})
        respuesta.raise_for_status()           # lanza error si el código HTTP es 4xx/5xx
    except requests.RequestException as error:
        raise ImportadorError(f"No pude descargar {url}: {error}") from error
    return respuesta.text


def analizar(html: str) -> Devocional:
    """Convierte el HTML en un objeto Devocional usando BeautifulSoup."""
    if BeautifulSoup is None:
        raise ImportadorError("Instala beautifulsoup4:  pip install beautifulsoup4")

    # "html.parser" es el analizador incluido en Python (no requiere nada más).
    sopa = BeautifulSoup(html, "html.parser")

    # .select_one(selector_css) busca UN elemento; .select(...) busca TODOS.
    # Los selectores CSS son los mismos que se usan para dar estilo a páginas web:
    #   "article#hoy"  → <article id="hoy">      ".versiculo" → class="versiculo"
    articulo = sopa.select_one("article#hoy")
    if articulo is None:
        raise ImportadorError("No encontré el artículo del día (¿cambió la página?).")

    cita = articulo.select_one("blockquote.versiculo cite")
    bloque = articulo.select_one("blockquote.versiculo")
    if cita is None or bloque is None:
        raise ImportadorError("El devocional no trae versículo.")

    referencia = cita.get_text(strip=True)
    # El texto del versículo es el del <blockquote> SIN el <cite>.
    cita.extract()                                   # quita el <cite> del árbol
    versiculo = " ".join(bloque.get_text().split())  # " ".join(split()) limpia espacios

    return Devocional(
        titulo=articulo.select_one("h2.titulo").get_text(strip=True),
        fecha=articulo.select_one("p.fecha").get_text(strip=True),
        referencia=referencia,
        versiculo=versiculo,
        reflexiones=[p.get_text(strip=True) for p in articulo.select("p.reflexion")],
        etiquetas=[li.get_text(strip=True) for li in articulo.select("ul.etiquetas li")],
    )


def devocional_de_ejemplo() -> Devocional:
    return analizar(HTML_EJEMPLO.read_text(encoding="utf-8"))
