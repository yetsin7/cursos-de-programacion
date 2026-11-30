# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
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
import time


def cronometrar(funcion):
    """Decorador: mide cuánto tarda la función y lo imprime."""
    @functools.wraps(funcion)                 # conserva el nombre y la docstring originales
    def envoltura(*args, **kwargs):           # *args/**kwargs: acepta cualquier argumento
        inicio = time.perf_counter()
        resultado = funcion(*args, **kwargs)  # ejecuta la función REAL
        milisegundos = (time.perf_counter() - inicio) * 1000
        print(f"  ⏱ {funcion.__name__} tardó {milisegundos:.2f} ms")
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
