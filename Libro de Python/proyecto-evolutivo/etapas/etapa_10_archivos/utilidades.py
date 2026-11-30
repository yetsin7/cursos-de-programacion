# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 08 — Módulos
# ARCHIVO: utilidades.py
# Funciones pequeñas de texto, sin depender del resto del programa.
# =============================================================================
#
# Este módulo NO importa nada nuestro: es "autosuficiente". Los módulos así son
# los más fáciles de reutilizar y de probar.
# =============================================================================

_SIN_ACENTOS = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(texto):
    """Minúsculas, sin espacios sobrantes y sin acentos."""
    return texto.strip().lower().translate(_SIN_ACENTOS)


def formatear_referencia(libro, capitulo, versiculo):
    """Devuelve la referencia en texto: 'Juan 3:16'."""
    return f"{libro} {capitulo}:{versiculo}"


def resumir(texto, largo=50):
    """Corta el texto con '...' si es largo."""
    if len(texto) <= largo:
        return texto
    return texto[:largo].rstrip() + "..."


def resaltar(texto, palabra):
    """Pone la palabra buscada en MAYÚSCULAS dentro del texto."""
    resultado, inicio, objetivo = texto, 0, normalizar(palabra)
    while True:
        posicion = normalizar(resultado).find(objetivo, inicio)
        if posicion == -1:
            return resultado
        fin = posicion + len(objetivo)
        resultado = resultado[:posicion] + resultado[posicion:fin].upper() + resultado[fin:]
        inicio = fin
