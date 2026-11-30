# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 27 — Concurrencia
# ARCHIVO: biblia/__main__.py
# =============================================================================
#
# ¡IMPORTANTE! Con procesos (ProcessPoolExecutor), Python vuelve a importar este archivo
# en cada proceso hijo. Sin el `if __name__ == "__main__":`, cada hijo arrancaría el
# programa completo otra vez... y crearía más hijos. Siempre protege el punto de entrada.
import sys

from biblia.cli import main

if __name__ == "__main__":
    sys.exit(main())
