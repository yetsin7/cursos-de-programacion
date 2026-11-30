# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: utilidades.py
# Funciones pequeñas de texto, sin depender del resto del programa.
# =============================================================================
#
# Este módulo NO importa nada nuestro: es "autosuficiente". Los módulos así son
# los más fáciles de reutilizar y de probar.
# =============================================================================

# =============================================================================
# >>> NUEVO: DECORADORES
# =============================================================================
# Un decorador es una función que RECIBE una función y devuelve otra versión
# mejorada de ella, sin tocar su código. Se aplica con @nombre sobre la función.
#
#     @cronometrar
#     def buscar(...): ...         equivale a:      buscar = cronometrar(buscar)

import functools
import logging
import time
from collections.abc import Iterator
from contextlib import contextmanager


log = logging.getLogger(__name__)      # >>> NUEVO: logger de este módulo ("biblia.utilidades")


def cronometrar(funcion):
    """Decorador: mide cuánto tarda la función y lo imprime."""
    @functools.wraps(funcion)                 # conserva el nombre y la docstring originales
    def envoltura(*args, **kwargs):           # *args/**kwargs: acepta cualquier argumento
        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)  # ejecuta la función REAL
        milisegundos = (time.perf_counter() - inicio) * 1000
        # >>> NUEVO: ya no ensucia la pantalla; se ve con BIBLIA_NIVEL_LOG=DEBUG y queda en el archivo.
        log.debug("%s tardó %.2f ms", funcion.__name__, milisegundos)
        return resultado
    return envoltura


def registrar_uso(funcion):
    """Decorador: cuenta cuántas veces se llamó a la función (guarda el contador en la función)."""
    @functools.wraps(funcion)
    def envoltura(*args, **kwargs):
        envoltura.llamadas += 1
        return funcion(*args, **kwargs)
    envoltura.llamadas = 0
    return envoltura


_SIN_ACENTOS = str.maketrans("áéíóúüñ", "aeiouun")


# >>> NUEVO: lru_cache recuerda los resultados ya calculados. Si pides normalizar
# el MISMO texto otra vez, responde al instante sin recalcular (memoización).
@functools.lru_cache(maxsize=4096)
def normalizar(texto: str) -> str:
    """Minúsculas, sin espacios sobrantes y sin acentos."""
    return texto.strip().lower().translate(_SIN_ACENTOS)


def formatear_referencia(libro: str, capitulo: int, versiculo: int) -> str:
    """Devuelve la referencia en texto: 'Juan 3:16'."""
    return f"{libro} {capitulo}:{versiculo}"


def resumir(texto: str, largo: int = 50) -> str:
    """Corta el texto con '...' si es largo."""
    if len(texto) <= largo:
        return texto
    return texto[:largo].rstrip() + "..."


def resaltar(texto: str, palabra: str) -> str:
    """Pone la palabra buscada en MAYÚSCULAS dentro del texto."""
    resultado, inicio, objetivo = texto, 0, normalizar(palabra)
    while True:
        posicion = normalizar(resultado).find(objetivo, inicio)
        if posicion == -1:
            return resultado
        fin = posicion + len(objetivo)
        resultado = resultado[:posicion] + resultado[posicion:fin].upper() + resultado[fin:]
        inicio = fin


# =============================================================================
# >>> NUEVO: ADMINISTRADOR DE CONTEXTO propio
# =============================================================================
# `with` garantiza que algo se "abra" y se "cierre" bien (como los archivos).
# Con @contextmanager podemos crear el nuestro usando un generador con UN yield:
# lo de ANTES del yield corre al entrar al `with`; lo de DESPUÉS, al salir
# (incluso si hubo un error gracias al try/finally).

@contextmanager
def medir(nombre: str) -> Iterator[None]:
    """Uso:   with medir("cargar datos"):  ...   → imprime cuánto tardó el bloque."""
    inicio = time.perf_counter()
    try:
        yield
    finally:
        log.debug("%s: %.2f ms", nombre, (time.perf_counter() - inicio) * 1000)
