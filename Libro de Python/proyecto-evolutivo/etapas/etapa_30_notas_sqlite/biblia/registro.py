# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: biblia/registro.py
# Configura el LOGGING: mensajes con nivel, hora y origen, a consola y a archivo.
# =============================================================================
#
# ¿Por qué no usar print() para diagnosticar?
#   · print no tiene niveles (¿es un detalle o un error grave?).
#   · print no se puede apagar sin borrar líneas de código.
#   · print no deja historial (un archivo) ni dice cuándo ni dónde ocurrió.
#
# Niveles, de menos a más grave:
#       DEBUG (detalle) < INFO (hito) < WARNING (algo raro) < ERROR (falló) < CRITICAL (desastre)
#
# En cada módulo se usa:    log = logging.getLogger(__name__)   →  log.info("...")
# Solo el PUNTO DE ENTRADA configura a dónde van los mensajes (esta función).
# =============================================================================

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from biblia.configuracion import Configuracion

FORMATO = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def configurar(config: Configuracion) -> logging.Logger:
    """Configura el logger raíz del programa ("biblia"). Se puede llamar varias veces sin duplicar."""
    raiz = logging.getLogger("biblia")
    raiz.setLevel(logging.DEBUG)                  # el logger deja pasar todo; los HANDLERS filtran
    for h in list(raiz.handlers):                 # evita mensajes duplicados si se reconfigura
        raiz.removeHandler(h)
        h.close()

    # Handler 1: consola. Solo avisos y errores, para no ensuciar la pantalla del usuario.
    consola = logging.StreamHandler()
    consola.setLevel(max(logging.WARNING, getattr(logging, config.nivel_log.upper())))
    consola.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    raiz.addHandler(consola)

    # Handler 2: archivo con rotación (al llegar a 500 KB crea biblia.log.1, .2... y no crece sin fin).
    config.archivo_log.parent.mkdir(parents=True, exist_ok=True)
    archivo = RotatingFileHandler(config.archivo_log, maxBytes=500_000, backupCount=3, encoding="utf-8")
    archivo.setLevel(getattr(logging, config.nivel_log.upper()))
    archivo.setFormatter(logging.Formatter(FORMATO))
    raiz.addHandler(archivo)

    raiz.propagate = False                         # no reenviar al logger raíz de Python
    return raiz
