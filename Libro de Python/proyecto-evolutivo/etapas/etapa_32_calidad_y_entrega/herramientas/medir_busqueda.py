# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 31 — Rendimiento
# ARCHIVO: herramientas/medir_busqueda.py
# Compara búsqueda lineal (SQL + Python) vs. índice invertido, y muestra dónde se va el tiempo.
#
# Uso (desde la carpeta de la etapa):     python -m herramientas.medir_busqueda
# =============================================================================

import cProfile
import pstats
import timeit

from biblia import consulta
from biblia.indice import IndiceInvertido


def main() -> None:
    biblia = consulta.biblia

    # 1) Construir el índice (se paga UNA vez).
    segundos = timeit.timeit(lambda: IndiceInvertido(biblia), number=1)
    indice = IndiceInvertido(biblia)
    print(f"Construir el índice: {segundos:.2f} s  ({len(indice)} versículos, {indice.vocabulario} palabras distintas)\n")

    # 2) timeit ejecuta varias veces y da un promedio confiable (una sola medición engaña).
    for texto in ["amor", "amor dios", "jehová pastor"]:
        lineal = timeit.timeit(lambda texto=texto: biblia.buscar(texto), number=3) / 3
        con_indice = timeit.timeit(lambda texto=texto: indice.buscar(texto), number=200) / 200
        print(f"«{texto}»".ljust(18),
              f"lineal {lineal * 1000:8.1f} ms | índice {con_indice * 1000:8.3f} ms | "
              f"{lineal / con_indice:8.0f}× más rápido | {len(indice.buscar(texto))} resultados")

    # 3) cProfile: ¿QUÉ función consume el tiempo? (el primer paso antes de optimizar nada)
    print("\nPerfil de la búsqueda lineal (top 5 por tiempo acumulado):")
    perfil = cProfile.Profile()
    perfil.runcall(biblia.buscar, "amor")
    pstats.Stats(perfil).sort_stats("cumulative").print_stats(5)


if __name__ == "__main__":
    main()
