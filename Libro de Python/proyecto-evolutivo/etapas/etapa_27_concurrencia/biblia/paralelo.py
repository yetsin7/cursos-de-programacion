# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 27 — Concurrencia
# ARCHIVO: biblia/paralelo.py
# Hacer varias cosas "a la vez": hilos, procesos y asyncio. Y medir si de verdad ayuda.
# =============================================================================
#
# Dos tipos de trabajo (la distinción MÁS importante del capítulo):
#   · Limitado por I/O (esperar disco, red, base de datos) → HILOS o ASYNCIO ayudan mucho.
#   · Limitado por CPU (calcular sin parar)                 → PROCESOS (en Python, por el GIL).
#
# El GIL (Global Interpreter Lock) deja que SOLO UN hilo ejecute código Python a la vez.
# Por eso los hilos no aceleran cálculos, pero sí permiten avanzar mientras otro espera.
# (Las versiones "free-threaded" de Python 3.13+ empiezan a cambiar esto, pero es experimental.)
# =============================================================================

from __future__ import annotations

import asyncio
import time
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

from biblia import consulta
from biblia.referencias import patron_palabra


# --- La tarea: contar cuántas veces aparece una palabra en un libro ------------------
def contar_en_libro(libro: str, palabra: str) -> tuple[str, int]:
    """Cuenta apariciones de la palabra (completa) en un libro. Devuelve (libro, cantidad).

    Cada hilo/proceso que la ejecute usará SU PROPIA conexión a SQLite (ver Etapa 19).
    """
    patron = patron_palabra(palabra)
    total = sum(len(patron.findall(v.texto)) for v in consulta.biblia.versiculos_de(libro))
    return libro, total


# --- Tres estrategias para la MISMA tarea --------------------------------------------
def secuencial(libros: list[str], palabra: str) -> dict[str, int]:
    return dict(contar_en_libro(libro, palabra) for libro in libros)


def con_hilos(libros: list[str], palabra: str, trabajadores: int = 4) -> dict[str, int]:
    # ThreadPoolExecutor: un "equipo" de hilos que reparte las tareas. map() conserva el orden.
    with ThreadPoolExecutor(max_workers=trabajadores) as equipo:
        return dict(equipo.map(contar_en_libro, libros, [palabra] * len(libros)))


def con_procesos(libros: list[str], palabra: str, trabajadores: int = 4) -> dict[str, int]:
    # Cada proceso es un Python aparte (con su propio GIL): sirven para trabajo de CPU.
    # Costo: arrancarlos y enviarles datos (pickle) tiene un precio.
    with ProcessPoolExecutor(max_workers=trabajadores) as equipo:
        return dict(equipo.map(contar_en_libro, libros, [palabra] * len(libros)))


def medir(estrategia: Callable[..., dict[str, int]], *args) -> tuple[float, dict[str, int]]:
    inicio = time.perf_counter()
    resultado = estrategia(*args)
    return time.perf_counter() - inicio, resultado


def comparar(palabra: str, libros: list[str] | None = None) -> list[tuple[str, float, int]]:
    """Ejecuta las 3 estrategias y devuelve [(nombre, segundos, total)]."""
    libros = libros or consulta.biblia.libros()
    filas = []
    for nombre, estrategia in [("secuencial", secuencial), ("hilos", con_hilos), ("procesos", con_procesos)]:
        segundos, resultado = medir(estrategia, libros, palabra)
        filas.append((nombre, segundos, sum(resultado.values())))
    return filas


# --- asyncio: miles de esperas con UN solo hilo --------------------------------------
async def _descargar_simulada(numero: int, espera: float, limite: asyncio.Semaphore) -> int:
    async with limite:                  # el semáforo permite como máximo N tareas a la vez
        await asyncio.sleep(espera)     # "await" = "mientras espero, deja que otros trabajen"
        return numero


async def descargar_todo(cantidad: int, espera: float = 0.1, concurrencia: int = 10) -> list[int]:
    """Simula `cantidad` descargas de red (cada una tarda `espera` s) con concurrencia limitada."""
    limite = asyncio.Semaphore(concurrencia)
    tareas = [_descargar_simulada(i, espera, limite) for i in range(cantidad)]
    return await asyncio.gather(*tareas)        # gather: lanza todas y espera a todas


def demo_asyncio(cantidad: int = 50, espera: float = 0.1, concurrencia: int = 10) -> tuple[float, float]:
    """Devuelve (segundos_reales, segundos_si_fuera_una_por_una)."""
    inicio = time.perf_counter()
    asyncio.run(descargar_todo(cantidad, espera, concurrencia))
    return time.perf_counter() - inicio, cantidad * espera
