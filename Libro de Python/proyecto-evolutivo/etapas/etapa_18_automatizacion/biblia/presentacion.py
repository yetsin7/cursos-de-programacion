# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
# ARCHIVO: biblia/presentacion.py
# Muestra versículos bonitos si la librería EXTERNA "rich" está instalada.
# =============================================================================
#
# Dependencia OPCIONAL: el programa funciona sin "rich"; con "rich" se ve mejor.
# Instalarla (con el entorno virtual activado):      pip install rich
#
# Patrón profesional: intentar el import y tener un plan B si falla.

try:
    from rich.console import Console
    from rich.panel import Panel
    _consola = Console()
    HAY_RICH = True
except ImportError:          # la librería no está instalada
    _consola = None
    HAY_RICH = False


def mostrar_versiculo(referencia, texto):
    """Imprime un versículo en un recuadro (con rich) o en texto simple (sin rich)."""
    if HAY_RICH:
        _consola.print(Panel(texto, title=referencia, border_style="cyan"))
    else:
        print(f"\n{referencia}\n{texto}")
