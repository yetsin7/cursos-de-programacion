# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: biblia/configuracion.py
# Las opciones del programa viven FUERA del código, con un orden de prioridad claro.
# =============================================================================
#
# Prioridad (la última gana):
#       1. Valores por defecto (en este archivo)
#       2. Archivo config.toml  (opciones del proyecto/usuario)
#       3. Variables de entorno BIBLIA_*  (ideal para servidores, contenedores y secretos)
#
# Así puedes cambiar el comportamiento SIN editar código:
#       BIBLIA_NIVEL_LOG=DEBUG python -m biblia dia
# =============================================================================

from __future__ import annotations

import os
import tomllib                       # lector de TOML incluido en Python 3.11+
from collections.abc import Mapping
from dataclasses import dataclass, fields
from pathlib import Path

from biblia.errores import BibliaError

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
ARCHIVO_CONFIG = RAIZ_PROYECTO / "config.toml"


class ConfiguracionInvalida(BibliaError):
    """Un valor de configuración no tiene sentido."""


@dataclass(frozen=True)
class Configuracion:
    nivel_log: str = "WARNING"                                   # DEBUG, INFO, WARNING, ERROR
    archivo_log: Path = RAIZ_PROYECTO / "logs" / "biblia.log"
    max_resultados: int = 15

    def __post_init__(self) -> None:
        # __post_init__ se ejecuta tras crear la dataclass: ideal para VALIDAR.
        if self.nivel_log.upper() not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ConfiguracionInvalida(f"nivel_log inválido: {self.nivel_log!r}")
        if not 1 <= self.max_resultados <= 1000:
            raise ConfiguracionInvalida("max_resultados debe estar entre 1 y 1000.")


def _convertir(campo_tipo, valor):
    """Las variables de entorno SIEMPRE son texto: las convertimos al tipo del campo."""
    if campo_tipo in (int, "int"):
        try:
            return int(valor)
        except ValueError:
            raise ConfiguracionInvalida(f"Se esperaba un número entero, llegó {valor!r}.") from None
    if campo_tipo in (Path, "Path"):
        return Path(valor)
    return valor


def cargar(ruta: Path = ARCHIVO_CONFIG, entorno: Mapping[str, str] | None = None) -> Configuracion:
    """Combina defaults + archivo TOML + variables de entorno."""
    entorno = os.environ if entorno is None else entorno
    valores: dict = {}

    if ruta.exists():
        try:
            with open(ruta, "rb") as archivo:                   # tomllib exige abrir en binario
                valores.update(tomllib.load(archivo).get("biblia", {}))
        except tomllib.TOMLDecodeError as error:
            raise ConfiguracionInvalida(f"{ruta.name} tiene errores de sintaxis: {error}") from error

    for campo in fields(Configuracion):
        clave = f"BIBLIA_{campo.name.upper()}"                  # nivel_log → BIBLIA_NIVEL_LOG
        if clave in entorno:
            valores[campo.name] = entorno[clave]

    tipos = {c.name: c.type for c in fields(Configuracion)}
    desconocidas = set(valores) - set(tipos)
    if desconocidas:
        raise ConfiguracionInvalida(f"Opciones desconocidas en la configuración: {sorted(desconocidas)}")
    return Configuracion(**{k: _convertir(tipos[k], v) for k, v in valores.items()})
