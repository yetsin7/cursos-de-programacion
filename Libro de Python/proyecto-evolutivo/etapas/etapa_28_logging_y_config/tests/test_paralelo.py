# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 27 — Concurrencia
# ARCHIVO: tests/test_paralelo.py
# =============================================================================
#
# Regla de oro: probamos que las tres estrategias den el MISMO RESULTADO (correcto).
# Los tiempos varían según la máquina, así que NO se prueban como si fueran exactos.

import asyncio
import time

from biblia import consulta, paralelo

LIBROS = ["Judas", "Filemón", "2 Juan"]          # libros cortos: la prueba es rápida


def test_las_tres_estrategias_dan_el_mismo_resultado():
    esperado = paralelo.secuencial(LIBROS, "Dios")
    assert paralelo.con_hilos(LIBROS, "Dios", trabajadores=3) == esperado
    assert paralelo.con_procesos(LIBROS, "Dios", trabajadores=2) == esperado
    assert esperado["Judas"] > 0


def test_conteo_coincide_con_un_calculo_directo():
    _, cantidad = paralelo.contar_en_libro("Judas", "Dios")
    manual = sum(v.texto.lower().split().count("dios") for v in consulta.biblia.versiculos_de("Judas"))
    assert cantidad >= manual            # la regex también cuenta "Dios," y "Dios;" con puntuación


def test_asyncio_es_mucho_mas_rapido_que_secuencial():
    inicio = time.perf_counter()
    resultado = asyncio.run(paralelo.descargar_todo(20, espera=0.05, concurrencia=20))
    assert resultado == list(range(20))                        # gather conserva el orden
    assert time.perf_counter() - inicio < 20 * 0.05 / 3        # secuencial serían 1 s


def test_el_semaforo_limita_la_concurrencia():
    # Con concurrencia=1, 4 tareas de 0.05 s tardan >= 0.2 s (van de una en una).
    inicio = time.perf_counter()
    asyncio.run(paralelo.descargar_todo(4, espera=0.05, concurrencia=1))
    assert time.perf_counter() - inicio >= 0.2
