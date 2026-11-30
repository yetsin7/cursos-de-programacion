# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 08 — Módulos
# ARCHIVO: consulta.py
# La LÓGICA de consulta: entender referencias y buscar en los datos.
# =============================================================================
#
# Aquí se ven los tres estilos de import:
#   import random                          → usas  random.choice(...)
#   from errores import ReferenciaInvalida → usas  ReferenciaInvalida  directo
#   import utilidades as util              → "as" le pone un alias más corto
# =============================================================================

import datetime                                   # módulo de la biblioteca estándar
import random                                     # otro módulo estándar

from datos_muestra import BIBLIA                  # nuestros propios módulos
from errores import ReferenciaInvalida, VersiculoNoEncontrado
import utilidades as util


def encontrar_libro(nombre_escrito):
    """Devuelve el nombre oficial del libro o lanza VersiculoNoEncontrado."""
    buscado = util.normalizar(nombre_escrito)
    for libro in BIBLIA:
        if util.normalizar(libro) == buscado:
            return libro
    raise VersiculoNoEncontrado(f"No tengo el libro «{nombre_escrito.strip()}».")


def parsear_referencia(texto):
    """Convierte "juan 3:16" en ("Juan", 3, 16) o lanza ReferenciaInvalida."""
    nombre, _, resto = texto.strip().rpartition(" ")
    capitulo, dos_puntos, versiculo = resto.partition(":")
    if not (nombre and dos_puntos and capitulo.isdigit() and versiculo.isdigit()):
        raise ReferenciaInvalida(f"«{texto.strip()}» no parece una referencia. Ejemplo: Juan 3:16")
    return encontrar_libro(nombre), int(capitulo), int(versiculo)


def buscar_versiculo(libro, capitulo, versiculo):
    """Devuelve el texto del versículo o lanza VersiculoNoEncontrado."""
    try:
        return BIBLIA[libro][capitulo][versiculo]
    except KeyError:
        raise VersiculoNoEncontrado(
            f"{libro} {capitulo}:{versiculo} no está en la mini-Biblia."
        ) from None


def leer_capitulo(libro, capitulo):
    """Devuelve el diccionario {número: texto} de un capítulo."""
    versiculos = BIBLIA.get(libro, {}).get(capitulo)
    if not versiculos:
        raise VersiculoNoEncontrado(f"{libro} {capitulo} no está en la mini-Biblia.")
    return versiculos


def buscar_palabra(palabra):
    """Devuelve una lista de (referencia, texto) donde aparece la palabra."""
    objetivo = util.normalizar(palabra)
    encontrados = []
    for libro, capitulos in BIBLIA.items():
        for capitulo, versiculos in capitulos.items():
            for numero, texto in versiculos.items():
                if objetivo in util.normalizar(texto):
                    encontrados.append((util.formatear_referencia(libro, capitulo, numero), texto))
    return encontrados


def listar_referencias():
    """Lista de todas las referencias (libro, capítulo, versículo) disponibles."""
    return [(l, c, v) for l, caps in BIBLIA.items() for c, vs in caps.items() for v in vs]


def versiculo_al_azar():
    """Una referencia cualquiera (cambia en cada llamada)."""
    return random.choice(listar_referencias())


def versiculo_del_dia():
    """Una referencia que es LA MISMA durante todo el día y cambia al siguiente.

    date.today().toordinal() es un número que aumenta 1 cada día; con el
    operador % lo convertimos en una posición válida de la lista.
    """
    referencias = listar_referencias()
    hoy = datetime.date.today().toordinal()
    return referencias[hoy % len(referencias)]
