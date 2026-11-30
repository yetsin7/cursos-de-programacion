# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 30 — Notas personales en SQLite
# ARCHIVO: tests/test_notas.py
# Bases de datos ":memory:" → viven en RAM y desaparecen al terminar: perfectas para pruebas.
# =============================================================================

import sqlite3

import pytest

from biblia import cli
from biblia.errores import BibliaError
from biblia.notas import MIGRACIONES, NotaNoEncontrada, RepositorioNotas


@pytest.fixture
def repo():
    r = RepositorioNotas(":memory:")
    yield r
    r.cerrar()


def test_crea_el_esquema_y_registra_la_version(repo):
    assert repo.version_esquema == len(MIGRACIONES)


def test_agregar_y_obtener_con_etiquetas_normalizadas(repo):
    nota_id = repo.agregar("Juan", 3, 16, "  Mi versículo  ", ["Fe", "fe", " PAZ ", ""])
    n = repo.obtener(nota_id)
    assert n.texto == "Mi versículo" and n.etiquetas == ("fe", "paz") and n.referencia == "Juan 3:16"


def test_nota_vacia_se_rechaza(repo):
    with pytest.raises(BibliaError):
        repo.agregar("Juan", 3, 16, "   ")


def test_listar_filtra_por_libro_y_etiqueta(repo):
    repo.agregar("Juan", 3, 16, "a", ["fe"])
    repo.agregar("Salmos", 23, 1, "b", ["paz"])
    repo.agregar("Salmos", 23, 2, "c", ["fe", "paz"])
    assert sorted(n.texto for n in repo.listar(libro="Salmos")) == ["b", "c"]
    assert sorted(n.texto for n in repo.listar(etiqueta="fe")) == ["a", "c"]
    assert [n.texto for n in repo.listar(libro="Salmos", etiqueta="fe")] == ["c"]


def test_editar_y_borrar(repo):
    i = repo.agregar("Juan", 3, 16, "viejo")
    repo.editar(i, "nuevo")
    assert repo.obtener(i).texto == "nuevo"
    repo.borrar(i)
    with pytest.raises(NotaNoEncontrada):
        repo.obtener(i)
    with pytest.raises(NotaNoEncontrada):
        repo.borrar(i)


def test_borrar_una_nota_borra_sus_etiquetas_en_cascada(repo):
    i = repo.agregar("Juan", 3, 16, "x", ["fe"])
    repo.borrar(i)
    assert repo._con.execute("SELECT COUNT(*) FROM etiquetas").fetchone()[0] == 0


def test_la_transaccion_deshace_todo_si_una_etiqueta_falla(repo):
    """Si falla a mitad de `agregar`, NO debe quedar una nota "a medias"."""
    repo._con.execute("DROP TABLE etiquetas")             # rompemos a propósito la tabla de etiquetas
    with pytest.raises(sqlite3.OperationalError):
        repo.agregar("Juan", 3, 16, "no debería quedar", ["fe"])
    assert repo.listar() == []                            # el INSERT de la nota también se deshizo


def test_migracion_desde_una_base_antigua_conserva_los_datos(tmp_path):
    """Simula a un usuario con la versión 1 del esquema que actualiza el programa."""
    ruta = tmp_path / "vieja.sqlite3"
    con = sqlite3.connect(ruta)
    con.executescript(MIGRACIONES[0])
    con.execute("INSERT INTO notas (libro, capitulo, numero, texto, creada) VALUES ('Juan',3,16,'antigua','2026-01-01')")
    con.execute("PRAGMA user_version = 1")
    con.commit()
    con.close()

    repo = RepositorioNotas(ruta)               # aplica SOLO la migración 2
    assert repo.version_esquema == 2 and repo.listar()[0].texto == "antigua"
    repo.cerrar()


def test_cli_de_notas_de_punta_a_punta(tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(cli, "ARCHIVO_NOTAS", tmp_path / "n.sqlite3")
    assert cli.main(["nota", "agregar", "Juan 3:16", "mi nota", "-e", "fe"]) == 0
    assert cli.main(["nota", "listar"]) == 0
    assert "#1 Juan 3:16: mi nota  [fe]" in capsys.readouterr().out
    assert cli.main(["nota", "borrar", "99"]) == 1                      # no existe → código 1
