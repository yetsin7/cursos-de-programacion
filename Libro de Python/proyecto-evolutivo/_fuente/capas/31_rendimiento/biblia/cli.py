# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 31 — Rendimiento
# ARCHIVO: biblia/cli.py
# Usar el programa SIN menú:   python -m biblia leer "Juan 3:16"
# =============================================================================
#
# Una herramienta de línea de comandos (CLI) se puede usar en scripts, en otros
# programas y por quien prefiere teclear a navegar menús. `argparse` (incluido en
# Python) lee los argumentos y genera la ayuda automáticamente.
#
#   python -m biblia                       → abre el menú interactivo (como siempre)
#   python -m biblia leer "Juan 3:16"      → imprime un versículo
#   python -m biblia leer "Salmos 23"      → un capítulo completo (pide un versículo cualquiera)
#   python -m biblia buscar amor --max 5   → busca
#   python -m biblia dia                   → versículo del día
#   python -m biblia azar                  → versículo al azar
#   python -m biblia estadisticas
#   python -m biblia favorito "Juan 3:16"  → guarda un favorito
#   python -m biblia --ayuda   (o -h)      → ayuda
#
# Convención: el programa devuelve un CÓDIGO DE SALIDA: 0 = todo bien, distinto de 0 =
# error. Así otros scripts pueden preguntar "¿funcionó?" ( echo $? ).
# =============================================================================

from __future__ import annotations

import argparse
import json
import logging
import sys

from biblia import __version__, almacenamiento, configuracion, consulta, estadisticas, referencias, registro
from biblia.errores import BibliaError
from biblia.indice import IndiceInvertido
from biblia.marcadores import Favorito
from biblia.notas import ARCHIVO_NOTAS, RepositorioNotas
from biblia.utilidades import resaltar


def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="biblia", description="Mi Biblia en Python — lectura y estudio desde la terminal.",
        epilog="Sin subcomando se abre el menú interactivo.", add_help=False)
    parser.add_argument("-h", "--ayuda", "--help", action="help", help="muestra esta ayuda y sale")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--json", action="store_true", help="salida en JSON (útil para otros programas)")

    sub = parser.add_subparsers(dest="comando", metavar="comando")

    leer = sub.add_parser("leer", help="lee un versículo, un rango o un capítulo")
    leer.add_argument("referencia", help='ej: "Juan 3:16", "Jn3.16-18", "1Co 13" o "Salmos 23"')

    buscar = sub.add_parser("buscar", help="busca una palabra en toda la Biblia")
    buscar.add_argument("palabra")
    buscar.add_argument("--exacta", action="store_true", help="palabra completa y varias a la vez: «amor dios» (usa el índice invertido)")
    buscar.add_argument("--max", type=int, default=None, metavar="N", help="máximo de resultados (por defecto, el de la configuración)")

    sub.add_parser("dia", help="versículo del día")
    sub.add_parser("azar", help="versículo al azar")
    sub.add_parser("estadisticas", help="resumen de la Biblia")

    nota = sub.add_parser("nota", help="notas personales (agregar, listar, buscar, editar, borrar)")
    acciones = nota.add_subparsers(dest="accion", required=True, metavar="acción")
    agregar = acciones.add_parser("agregar", help="agrega una nota a un versículo")
    agregar.add_argument("referencia")
    agregar.add_argument("texto")
    agregar.add_argument("-e", "--etiqueta", action="append", default=[], help="se puede repetir: -e fe -e paz")
    listar = acciones.add_parser("listar", help="lista tus notas")
    listar.add_argument("--libro")
    listar.add_argument("--etiqueta")
    buscar_nota = acciones.add_parser("buscar", help="busca en el texto de tus notas")
    buscar_nota.add_argument("texto")
    editar = acciones.add_parser("editar", help="cambia el texto de una nota")
    editar.add_argument("id", type=int)
    editar.add_argument("texto")
    borrar = acciones.add_parser("borrar", help="borra una nota")
    borrar.add_argument("id", type=int)

    fav = sub.add_parser("favorito", help="guarda un versículo favorito")
    fav.add_argument("referencia")
    return parser


_indice_cache = None


def _indice():
    """Construye el índice la primera vez que se necesita (≈1 s) y lo reutiliza."""
    global _indice_cache
    if _indice_cache is None:
        _indice_cache = IndiceInvertido(consulta.biblia)
    return _indice_cache


def _mostrar(versiculos, como_json: bool) -> None:
    if como_json:
        print(json.dumps([{"referencia": v.referencia, "texto": v.texto} for v in versiculos],
                         ensure_ascii=False, indent=2))
    else:
        for v in versiculos:
            print(f"{v.referencia}\n{v.texto}\n")


def ejecutar(args: argparse.Namespace) -> int:
    """Ejecuta el subcomando elegido. Devuelve el código de salida."""
    if args.comando == "leer":
        # >>> NUEVO: una sola línea entiende versículo, rango y capítulo (gracias a la regex).
        _mostrar(consulta.resolver(args.referencia), args.json)
    elif args.comando == "buscar":
        if len(args.palabra.strip()) < 3:
            raise BibliaError("La palabra debe tener al menos 3 letras.")
        maximo = args.max or args.config.max_resultados
        encontrados = [] if args.exacta else consulta.biblia.buscar(args.palabra)
        if args.exacta:
            # >>> NUEVO (Etapa 31): el índice invertido responde palabras completas Y combinaciones.
            encontrados = _indice().buscar(args.palabra)
        _mostrar(encontrados[:maximo], args.json)
        if not args.json:
            print(f"({len(encontrados)} resultado(s); mostrando {min(len(encontrados), maximo)})")
    elif args.comando == "dia":
        _mostrar([consulta.versiculo_del_dia()], args.json)
    elif args.comando == "azar":
        _mostrar([consulta.versiculo_al_azar()], args.json)
    elif args.comando == "estadisticas":
        print("\n".join(estadisticas.resumen(consulta.biblia)))
    elif args.comando == "nota":
        return _ejecutar_nota(args)
    elif args.comando == "favorito":
        versiculo = consulta.pedir_versiculo(args.referencia)
        marcadores = almacenamiento.cargar_marcadores(consulta.biblia)
        if marcadores.agregar(Favorito(versiculo)):
            almacenamiento.guardar_marcadores(marcadores)
            print(f"★ Guardado: {versiculo.referencia}")
        else:
            print("Ya estaba en tus favoritos.")
    return 0


def _ejecutar_nota(args: argparse.Namespace) -> int:
    repo = RepositorioNotas(ARCHIVO_NOTAS)
    try:
        if args.accion == "agregar":
            libro, capitulo, numero = consulta.parsear_referencia(args.referencia)
            consulta.biblia.obtener(libro, capitulo, numero)            # valida que el versículo exista
            nota_id = repo.agregar(libro, capitulo, numero, args.texto, args.etiqueta)
            print(f"Nota {nota_id} guardada en {libro} {capitulo}:{numero}.")
        elif args.accion in ("listar", "buscar"):
            notas = repo.listar(args.libro, args.etiqueta) if args.accion == "listar" else repo.buscar(args.texto)
            for n in notas:
                etiquetas = f"  [{', '.join(n.etiquetas)}]" if n.etiquetas else ""
                print(f"#{n.id} {n.referencia}: {n.texto}{etiquetas}")
            if not notas:
                print("No hay notas que coincidan.")
        elif args.accion == "editar":
            repo.editar(args.id, args.texto)
            print(f"Nota {args.id} actualizada.")
        elif args.accion == "borrar":
            repo.borrar(args.id)
            print(f"Nota {args.id} borrada.")
    finally:
        repo.cerrar()
    return 0


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada. `argv` se puede pasar en las pruebas; si es None se leen los argumentos reales."""
    argv = sys.argv[1:] if argv is None else argv
    args = crear_parser().parse_args(argv)
    try:
        args.config = configuracion.cargar()
    except BibliaError as error:
        print(f"Error de configuración: {error}", file=sys.stderr)
        return 1
    registro.configurar(args.config)                 # >>> NUEVO: el punto de entrada configura el logging
    log = logging.getLogger("biblia.cli")
    log.info("Inicio: argv=%s", argv)
    if args.comando is None:                       # sin subcomando → menú interactivo
        from biblia.app import main as menu
        menu()
        return 0
    try:
        return ejecutar(args)
    except BibliaError as error:
        log.error("Falló %s: %s", args.comando, error)      # queda en el archivo de log...
        print(f"Error: {error}", file=sys.stderr)           # ...y se le explica al usuario
        return 1
    except Exception:
        log.exception("Error inesperado")            # .exception guarda el traceback COMPLETO en el log
        print("Error inesperado. Revisa logs/biblia.log para ver el detalle.", file=sys.stderr)
        return 70


if __name__ == "__main__":
    sys.exit(main())
