# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 16 — Bases de datos
# ARCHIVO: modelos.py
# Las CLASES que representan el mundo bíblico: Versiculo y Biblia.
# =============================================================================
#
# Una CLASE es un molde; un OBJETO es una pieza hecha con ese molde.
#   class Versiculo  → el molde          Versiculo("Juan", 3, 16, "...") → un objeto
# Un objeto junta DATOS (atributos) y COMPORTAMIENTO (métodos).
# =============================================================================

from __future__ import annotations      # permite usar tipos de clases definidas más abajo

from collections.abc import Iterator
from dataclasses import dataclass, field
from itertools import islice
from typing import Protocol

from biblia.errores import VersiculoNoEncontrado
from biblia import utilidades as util


@dataclass(frozen=True)
class Versiculo:
    """Un versículo: dónde está (libro, capítulo, número) y qué dice.

    @dataclass escribe POR NOSOTROS __init__, __repr__ y __eq__ a partir de los
    campos con tipo. `frozen=True` hace el objeto INMUTABLE (y por eso hashable:
    sirve en sets y como clave de diccionario). Compara esto con la Etapa 09,
    donde escribimos todo eso a mano (¡30 líneas menos!).
    """

    libro: str
    capitulo: int
    numero: int
    # compare=False → el texto NO cuenta para la igualdad: dos versículos son
    # "el mismo" si tienen la misma ubicación, aunque el texto sea de otra versión.
    texto: str = field(compare=False, repr=False)

    @property
    def referencia(self) -> str:
        return util.formatear_referencia(self.libro, self.capitulo, self.numero)

    @property
    def clave(self) -> tuple[str, int, int]:
        return (self.libro, self.capitulo, self.numero)

    def contiene(self, palabra: str) -> bool:
        """¿Aparece la palabra en el texto (ignorando mayúsculas y acentos)?"""
        return util.normalizar(palabra) in util.normalizar(self.texto)

    def __str__(self) -> str:
        return f"{self.referencia}\n{self.texto}"


class Biblia:
    """La colección de todos los versículos. Sabe buscar y listar."""

    def __init__(self, datos: dict[str, dict[int, dict[int, str]]]) -> None:
        # `datos` es el diccionario anidado de datos_muestra.py.
        # El guion bajo inicial (_versiculos) es una CONVENCIÓN: "uso interno,
        # no lo toques desde afuera". Eso se llama ENCAPSULAMIENTO.
        self._versiculos = {}
        for libro, capitulos in datos.items():
            for capitulo, versiculos in capitulos.items():
                for numero, texto in versiculos.items():
                    v = Versiculo(libro, capitulo, numero, texto)
                    self._versiculos[v.clave] = v

    # Métodos mágicos de "colección": la Biblia se comporta como una lista.
    def __len__(self) -> int:
        return len(self._versiculos)          # len(biblia) funciona

    def __iter__(self) -> Iterator[Versiculo]:
        return iter(self._versiculos.values())  # for v in biblia: funciona

    def obtener(self, libro: str, capitulo: int, numero: int) -> Versiculo:
        try:
            return self._versiculos[(libro, capitulo, numero)]
        except KeyError:
            raise VersiculoNoEncontrado(
                f"{libro} {capitulo}:{numero} no está en la mini-Biblia."
            ) from None

    def capitulo(self, libro: str, capitulo: int) -> list[Versiculo]:
        """Lista de versículos de un capítulo (en orden)."""
        resultado = [v for v in self if v.libro == libro and v.capitulo == capitulo]
        if not resultado:
            raise VersiculoNoEncontrado(f"{libro} {capitulo} no está en la mini-Biblia.")
        return sorted(resultado, key=lambda v: v.numero)

    def rango(self, libro: str, capitulo: int, desde: int, hasta: int) -> list[Versiculo]:
        """Versículos de `desde` a `hasta` (ambos incluidos). Ej: Juan 3:16-18.

        Esta función se escribió con TDD: primero las pruebas (tests/test_modelos.py),
        luego este código, hasta que las pruebas pasaron.
        """
        if desde > hasta:
            raise VersiculoNoEncontrado(f"Rango inválido: {desde}-{hasta}.")
        resultado = [v for v in self.capitulo(libro, capitulo) if desde <= v.numero <= hasta]
        if not resultado:
            raise VersiculoNoEncontrado(f"{libro} {capitulo}:{desde}-{hasta} no está en la mini-Biblia.")
        return resultado

    def libros(self) -> list[str]:
        """Nombres de libros sin repetir y en el orden en que aparecen."""
        return list(dict.fromkeys(v.libro for v in self))

    def buscar(self, palabra: str) -> list[Versiculo]:
        # >>> NUEVO: lista por COMPRENSIÓN — la forma compacta de "recorrer, filtrar y juntar".
        return [v for v in self if v.contiene(palabra)]

    def buscar_perezoso(self, palabra: str, limite: int | None = None) -> Iterator[Versiculo]:
        """Igual que buscar(), pero es un GENERADOR: entrega un resultado a la vez.

        `yield` pausa la función y entrega un valor; al pedir el siguiente, continúa
        justo donde quedó. Así no se arma toda la lista en memoria: útil con
        31,103 versículos si solo quieres los primeros.
        """
        coincidencias = (v for v in self if v.contiene(palabra))
        # >>> NUEVO: itertools.islice toma solo los primeros `limite` de CUALQUIER iterable,
        # sin construir la lista completa. Con limite=None devuelve todos.
        yield from islice(coincidencias, limite)

    def versiculos_de(self, libro: str) -> Iterator[Versiculo]:
        """Generador de los versículos de un libro."""
        return (v for v in self if v.libro == libro)      # expresión generadora


    # >>> NUEVO (Etapa 16): métodos que también tendrá el repositorio SQLite.
    def abreviaturas(self) -> dict[str, str]:
        """La mini-Biblia no tiene abreviaturas (la base de datos real sí)."""
        return {}

    def contar_por_libro(self) -> dict[str, int]:
        return {libro: sum(1 for _ in self.versiculos_de(libro)) for libro in self.libros()}

    def por_posicion(self, posicion: int) -> Versiculo:
        return list(self._versiculos.values())[posicion]


class FuenteBiblia(Protocol):
    """Un PROTOCOLO describe una "interfaz": cualquier clase con estos métodos sirve.

    `Biblia` (memoria) y `RepositorioSQLite` (base de datos) lo cumplen sin heredar
    de nada. Se llama *duck typing estructural*: "si camina como pato y hace
    cuac como pato, es un pato".
    """

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Versiculo]: ...
    def obtener(self, libro: str, capitulo: int, numero: int) -> Versiculo: ...
    def capitulo(self, libro: str, capitulo: int) -> list[Versiculo]: ...
    def rango(self, libro: str, capitulo: int, desde: int, hasta: int) -> list[Versiculo]: ...
    def libros(self) -> list[str]: ...
    def abreviaturas(self) -> dict[str, str]: ...
    def buscar(self, palabra: str) -> list[Versiculo]: ...
    def versiculos_de(self, libro: str) -> Iterator[Versiculo]: ...
    def contar_por_libro(self) -> dict[str, int]: ...
    def por_posicion(self, posicion: int) -> Versiculo: ...
