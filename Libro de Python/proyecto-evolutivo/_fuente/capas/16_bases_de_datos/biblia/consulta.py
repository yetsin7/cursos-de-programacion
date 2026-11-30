# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 16 — Bases de datos
# ARCHIVO: consulta.py
# Parseo de referencias + acceso a la Biblia (ahora un objeto).
# =============================================================================

from __future__ import annotations

import datetime
import random

from biblia.datos_muestra import BIBLIA
from biblia.errores import ReferenciaInvalida, VersiculoNoEncontrado
from biblia.modelos import Biblia, FuenteBiblia, Versiculo
from biblia.repositorio import BaseDeDatosNoEncontrada, RepositorioSQLite
from biblia import utilidades as util
from biblia.utilidades import cronometrar, registrar_uso

# >>> NUEVO: una sola instancia de Biblia, creada UNA vez al importar el módulo.
def crear_fuente() -> FuenteBiblia:
    """Usa la Biblia REAL (SQLite) si está disponible; si no, la mini-Biblia en memoria."""
    try:
        return RepositorioSQLite()
    except BaseDeDatosNoEncontrada:
        print("(No encontré la base de datos real: uso la mini-Biblia de ejemplo.)")
        return Biblia(BIBLIA)


biblia: FuenteBiblia = crear_fuente()


def encontrar_libro(nombre_escrito: str) -> str:
    """Devuelve el nombre oficial del libro o lanza VersiculoNoEncontrado."""
    buscado = util.normalizar(nombre_escrito)
    for libro in biblia.libros():
        if util.normalizar(libro) == buscado:
            return libro
    if buscado in biblia.abreviaturas():             # >>> NUEVO: acepta "Jn", "Gn", "1Co"...
        return biblia.abreviaturas()[buscado]
    raise VersiculoNoEncontrado(f"No tengo el libro «{nombre_escrito.strip()}».")


def parsear_referencia(texto: str) -> tuple[str, int, int]:
    """Convierte "juan 3:16" en ("Juan", 3, 16) o lanza ReferenciaInvalida."""
    nombre, _, resto = texto.strip().rpartition(" ")
    capitulo, dos_puntos, versiculo = resto.partition(":")
    if not (nombre and dos_puntos and capitulo.isdigit() and versiculo.isdigit()):
        raise ReferenciaInvalida(f"«{texto.strip()}» no parece una referencia. Ejemplo: Juan 3:16")
    return encontrar_libro(nombre), int(capitulo), int(versiculo)


def pedir_versiculo(texto_referencia: str) -> Versiculo:
    """Atajo: del texto escrito por el usuario al OBJETO Versiculo."""
    return biblia.obtener(*parsear_referencia(texto_referencia))


@registrar_uso
def versiculo_al_azar() -> Versiculo:
    return biblia.por_posicion(random.randrange(len(biblia)))


def versiculo_del_dia() -> Versiculo:
    """El mismo versículo todo el día (usa la fecha, no el azar)."""
    return biblia.por_posicion(datetime.date.today().toordinal() % len(biblia))
