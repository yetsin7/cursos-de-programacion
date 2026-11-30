# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 16 — Bases de datos
# ARCHIVO: biblia/repositorio.py
# La Biblia REAL (31,103 versículos) leída desde una base de datos SQLite.
# =============================================================================
#
# SQLite es una base de datos que vive en UN archivo y viene con Python
# (módulo `sqlite3`): no hay que instalar ni configurar ningún servidor.
#
# PATRÓN REPOSITORIO: esta clase esconde los detalles de SQL detrás de los mismos
# métodos que ya tenía `Biblia` (obtener, buscar, capitulo...). El resto del
# programa no sabe si los datos vienen de memoria o de una base de datos.
# =============================================================================

from __future__ import annotations

import sqlite3
import threading
from collections.abc import Iterator
from pathlib import Path

from biblia import utilidades as util
from biblia.errores import BibliaError, VersiculoNoEncontrado
from biblia.modelos import Versiculo


class BaseDeDatosNoEncontrada(BibliaError):
    """No se encontró el archivo .sqlite3 de la Biblia."""


def buscar_archivo_bd(nombre: str = "biblia_rv60.sqlite3") -> Path | None:
    """Busca `datos/<nombre>` subiendo por las carpetas padre (sirve dentro del libro)."""
    for carpeta in Path(__file__).resolve().parents:
        candidato = carpeta / "datos" / nombre
        if candidato.exists():
            return candidato
    return None


def limpiar_texto(crudo: str) -> str:
    """Quita las marcas Strong del texto:  'amó<S>25</S> Dios'  →  'amó Dios'.

    Buscamos cada "<S>" y cortamos hasta su "</S>" (incluyendo el número de en medio).
    Funciona, pero es largo y frágil: en la Etapa 26 lo resolveremos con
    UNA línea de expresiones regulares.
    """
    texto = crudo
    while True:
        inicio = texto.find("<S>")
        if inicio == -1:                        # ya no quedan marcas
            break
        fin = texto.find("</S>", inicio)
        if fin == -1:                           # marca mal cerrada: cortamos y salimos
            texto = texto[:inicio]
            break
        texto = texto[:inicio] + texto[fin + len("</S>"):]
    # " ".join(texto.split()) colapsa espacios repetidos en uno solo.
    return " ".join(texto.split())


class RepositorioSQLite:
    """Misma "interfaz" que `Biblia`, pero respaldada por SQLite."""

    def __init__(self, ruta: Path | str | None = None) -> None:
        ruta = Path(ruta) if ruta else buscar_archivo_bd()
        if ruta is None or not ruta.exists():
            raise BaseDeDatosNoEncontrada("No encontré datos/biblia_rv60.sqlite3.")
        self._ruta = ruta
        # Una conexión de SQLite solo puede usarse en el hilo que la creó. Los servidores
        # atienden cada petición en un hilo distinto (Etapa 19), así que guardamos UNA
        # CONEXIÓN POR HILO con threading.local() (cada hilo ve su propio valor).
        self._local = threading.local()
        self._nombres = {r["book_number"]: r["long_name"]
                         for r in self._con.execute("SELECT book_number, long_name FROM books")}
        self._numeros = {nombre: numero for numero, nombre in self._nombres.items()}
        self._abreviaturas = {util.normalizar(r["short_name"]): r["long_name"]
                              for r in self._con.execute("SELECT short_name, long_name FROM books")}

    @property
    def _con(self) -> sqlite3.Connection:
        """La conexión del hilo actual (se crea la primera vez que el hilo la necesita)."""
        con = getattr(self._local, "con", None)
        if con is None:
            # mode=ro: abrir en SOLO LECTURA (la Biblia no debe modificarse por accidente).
            con = sqlite3.connect(f"file:{self._ruta}?mode=ro", uri=True)
            # row_factory permite acceder a las columnas por nombre: fila["text"].
            con.row_factory = sqlite3.Row
            # Registramos funciones de Python para usarlas DENTRO de las consultas SQL.
            con.create_function("limpio", 1, limpiar_texto)
            con.create_function("norm", 1, lambda t: util.normalizar(limpiar_texto(t)))
            self._local.con = con
        return con

    # --- Conversión fila → objeto ---------------------------------------------
    def _a_versiculo(self, fila: sqlite3.Row) -> Versiculo:
        return Versiculo(self._nombres[fila["book_number"]], int(fila["chapter"]),
                         int(fila["verse"]), limpiar_texto(fila["text"]))

    # --- Misma interfaz que Biblia ---------------------------------------------
    def __len__(self) -> int:
        return self._con.execute("SELECT COUNT(*) FROM verses").fetchone()[0]

    def __iter__(self) -> Iterator[Versiculo]:
        # El cursor es perezoso: trae las filas a medida que se recorren.
        for fila in self._con.execute("SELECT * FROM verses ORDER BY book_number, chapter, verse"):
            yield self._a_versiculo(fila)

    def obtener(self, libro: str, capitulo: int, numero: int) -> Versiculo:
        # Los "?" son PARÁMETROS: SQLite inserta los valores de forma SEGURA.
        # NUNCA armes SQL con f-strings (f"... {dato}"): permite "inyección SQL".
        fila = self._con.execute(
            "SELECT * FROM verses WHERE book_number = ? AND chapter = ? AND verse = ?",
            (self._numeros.get(libro, -1), capitulo, numero),
        ).fetchone()
        if fila is None:
            raise VersiculoNoEncontrado(f"{libro} {capitulo}:{numero} no existe.")
        return self._a_versiculo(fila)

    def capitulo(self, libro: str, capitulo: int) -> list[Versiculo]:
        filas = self._con.execute(
            "SELECT * FROM verses WHERE book_number = ? AND chapter = ? ORDER BY verse",
            (self._numeros.get(libro, -1), capitulo),
        ).fetchall()
        if not filas:
            raise VersiculoNoEncontrado(f"{libro} {capitulo} no existe.")
        return [self._a_versiculo(f) for f in filas]

    def rango(self, libro: str, capitulo: int, desde: int, hasta: int) -> list[Versiculo]:
        if desde > hasta:
            raise VersiculoNoEncontrado(f"Rango inválido: {desde}-{hasta}.")
        filas = self._con.execute(
            "SELECT * FROM verses WHERE book_number = ? AND chapter = ? AND verse BETWEEN ? AND ? ORDER BY verse",
            (self._numeros.get(libro, -1), capitulo, desde, hasta),
        ).fetchall()
        if not filas:
            raise VersiculoNoEncontrado(f"{libro} {capitulo}:{desde}-{hasta} no existe.")
        return [self._a_versiculo(f) for f in filas]

    def libros(self) -> list[str]:
        return [r["long_name"] for r in self._con.execute("SELECT long_name FROM books ORDER BY book_number")]

    def abreviaturas(self) -> dict[str, str]:
        return self._abreviaturas

    def buscar_perezoso(self, palabra: str, limite: int | None = None) -> Iterator[Versiculo]:
        # norm(text) LIKE ? → el filtro lo hace SQLite (rápido), no Python.
        sql = "SELECT * FROM verses WHERE norm(text) LIKE ? ORDER BY book_number, chapter, verse"
        parametros: tuple = (f"%{util.normalizar(palabra)}%",)
        if limite is not None:
            sql += " LIMIT ?"
            parametros += (limite,)
        for fila in self._con.execute(sql, parametros):
            yield self._a_versiculo(fila)

    def buscar(self, palabra: str) -> list[Versiculo]:
        return list(self.buscar_perezoso(palabra))

    def versiculos_de(self, libro: str) -> Iterator[Versiculo]:
        for fila in self._con.execute(
            "SELECT * FROM verses WHERE book_number = ? ORDER BY chapter, verse",
            (self._numeros.get(libro, -1),),
        ):
            yield self._a_versiculo(fila)

    def contar_por_libro(self) -> dict[str, int]:
        """Una sola consulta con GROUP BY (mucho más rápido que contar en Python)."""
        filas = self._con.execute(
            "SELECT book_number, COUNT(*) AS n FROM verses GROUP BY book_number ORDER BY book_number")
        return {self._nombres[f["book_number"]]: f["n"] for f in filas}

    def por_posicion(self, posicion: int) -> Versiculo:
        fila = self._con.execute(
            "SELECT * FROM verses ORDER BY book_number, chapter, verse LIMIT 1 OFFSET ?", (posicion,)
        ).fetchone()
        return self._a_versiculo(fila)

    def cerrar(self) -> None:
        con = getattr(self._local, "con", None)
        if con is not None:
            con.close()
            self._local.con = None
