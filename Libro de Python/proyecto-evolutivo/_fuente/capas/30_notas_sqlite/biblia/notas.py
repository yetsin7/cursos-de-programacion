# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 30 — Notas personales en SQLite (escritura, transacciones, migraciones)
# ARCHIVO: biblia/notas.py
# =============================================================================
#
# La Biblia (Etapa 16) es de SOLO LECTURA. Tus notas son datos TUYOS que se crean, editan
# y borran: necesitan una segunda base de datos, de lectura y ESCRITURA.
#
# Aquí aparecen ideas nuevas:
#   · INSERT / UPDATE / DELETE y `commit`
#   · TRANSACCIONES: varias operaciones que se guardan juntas o no se guardan
#   · MIGRACIONES: cambiar la estructura de la base sin perder los datos de nadie
#   · Claves foráneas e índices
# =============================================================================

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from biblia.errores import BibliaError

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
ARCHIVO_NOTAS = RAIZ_PROYECTO / "datos_usuario" / "notas.sqlite3"


class NotaNoEncontrada(BibliaError):
    """No existe una nota con ese id."""


# --- MIGRACIONES: una lista ordenada de cambios. El índice + 1 es la "versión" del esquema. ---
# Regla de oro: NUNCA edites una migración ya publicada; agrega una nueva al final.
MIGRACIONES = [
    # v1: estructura inicial
    """
    CREATE TABLE notas (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        libro     TEXT    NOT NULL,
        capitulo  INTEGER NOT NULL,
        numero    INTEGER NOT NULL,
        texto     TEXT    NOT NULL CHECK (length(texto) > 0),
        creada    TEXT    NOT NULL
    );
    CREATE INDEX idx_notas_versiculo ON notas (libro, capitulo, numero);
    """,
    # v2: etiquetas (una fila por nota+etiqueta)
    """
    CREATE TABLE etiquetas (
        nota_id  INTEGER NOT NULL REFERENCES notas(id) ON DELETE CASCADE,
        etiqueta TEXT    NOT NULL,
        PRIMARY KEY (nota_id, etiqueta)
    );
    """,
]


@dataclass(frozen=True)
class Nota:
    id: int
    libro: str
    capitulo: int
    numero: int
    texto: str
    creada: str
    etiquetas: tuple[str, ...] = ()

    @property
    def referencia(self) -> str:
        return f"{self.libro} {self.capitulo}:{self.numero}"


class RepositorioNotas:
    def __init__(self, ruta: Path | str = ARCHIVO_NOTAS) -> None:
        self.ruta = Path(ruta)
        if str(ruta) != ":memory:":
            self.ruta.parent.mkdir(parents=True, exist_ok=True)
        self._con = sqlite3.connect(str(ruta))
        self._con.row_factory = sqlite3.Row
        self._con.execute("PRAGMA foreign_keys = ON")       # SQLite NO verifica claves foráneas si no lo pides
        self._migrar()

    def _migrar(self) -> None:
        """Aplica las migraciones pendientes. `PRAGMA user_version` guarda la versión en el propio archivo."""
        actual = self._con.execute("PRAGMA user_version").fetchone()[0]
        for numero, sql in enumerate(MIGRACIONES[actual:], start=actual + 1):
            # executescript hace su propio COMMIT; por eso el cambio de versión va en el MISMO script:
            # si algo falla, ni el esquema ni la versión quedan a medias.
            self._con.executescript(f"BEGIN;\n{sql}\nPRAGMA user_version = {numero};\nCOMMIT;")

    @property
    def version_esquema(self) -> int:
        return self._con.execute("PRAGMA user_version").fetchone()[0]

    # --- CRUD ----------------------------------------------------------------------
    def agregar(self, libro: str, capitulo: int, numero: int, texto: str, etiquetas: list[str] | None = None) -> int:
        texto = texto.strip()
        if not texto:
            raise BibliaError("La nota no puede estar vacía.")
        # `with self._con:` abre una TRANSACCIÓN: si algo falla a mitad, se deshace TODO (rollback).
        with self._con:
            cursor = self._con.execute(
                "INSERT INTO notas (libro, capitulo, numero, texto, creada) VALUES (?, ?, ?, ?, ?)",
                (libro, capitulo, numero, texto, datetime.now().isoformat(timespec="seconds")),
            )
            nota_id = cursor.lastrowid
            for etiqueta in sorted({e.strip().lower() for e in (etiquetas or []) if e.strip()}):
                self._con.execute("INSERT INTO etiquetas (nota_id, etiqueta) VALUES (?, ?)", (nota_id, etiqueta))
        return nota_id

    def _a_nota(self, fila: sqlite3.Row) -> Nota:
        etiquetas = tuple(r[0] for r in self._con.execute(
            "SELECT etiqueta FROM etiquetas WHERE nota_id = ? ORDER BY etiqueta", (fila["id"],)))
        return Nota(fila["id"], fila["libro"], fila["capitulo"], fila["numero"], fila["texto"], fila["creada"], etiquetas)

    def obtener(self, nota_id: int) -> Nota:
        fila = self._con.execute("SELECT * FROM notas WHERE id = ?", (nota_id,)).fetchone()
        if fila is None:
            raise NotaNoEncontrada(f"No existe la nota {nota_id}.")
        return self._a_nota(fila)

    def listar(self, libro: str | None = None, etiqueta: str | None = None) -> list[Nota]:
        sql, params = "SELECT DISTINCT n.* FROM notas n", []
        if etiqueta:
            sql += " JOIN etiquetas e ON e.nota_id = n.id"      # JOIN: unir tablas relacionadas
        condiciones = []
        if libro:
            condiciones.append("n.libro = ?")
            params.append(libro)
        if etiqueta:
            condiciones.append("e.etiqueta = ?")
            params.append(etiqueta.lower())
        if condiciones:
            sql += " WHERE " + " AND ".join(condiciones)      # armamos el WHERE, pero los VALORES siguen siendo ?
        sql += " ORDER BY n.creada DESC, n.id DESC"
        return [self._a_nota(f) for f in self._con.execute(sql, params)]

    def buscar(self, texto: str) -> list[Nota]:
        filas = self._con.execute("SELECT * FROM notas WHERE texto LIKE ? ORDER BY id DESC", (f"%{texto}%",))
        return [self._a_nota(f) for f in filas]

    def editar(self, nota_id: int, nuevo_texto: str) -> None:
        if not nuevo_texto.strip():
            raise BibliaError("La nota no puede quedar vacía.")
        with self._con:
            cambios = self._con.execute("UPDATE notas SET texto = ? WHERE id = ?", (nuevo_texto.strip(), nota_id)).rowcount
        if cambios == 0:
            raise NotaNoEncontrada(f"No existe la nota {nota_id}.")

    def borrar(self, nota_id: int) -> None:
        with self._con:
            cambios = self._con.execute("DELETE FROM notas WHERE id = ?", (nota_id,)).rowcount
        if cambios == 0:
            raise NotaNoEncontrada(f"No existe la nota {nota_id}.")     # sus etiquetas se borran solas (CASCADE)

    def cerrar(self) -> None:
        self._con.close()
