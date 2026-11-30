# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 13 — Entorno virtual y pip
# ARCHIVO: errores.py
# Las excepciones propias del programa.
# =============================================================================
#
# Un módulo con una sola responsabilidad. Los demás archivos harán:
#     from errores import BibliaError, ReferenciaInvalida
# =============================================================================


class BibliaError(Exception):
    """Error base de este programa: todos nuestros errores heredan de aquí."""


class ReferenciaInvalida(BibliaError):
    """El texto escrito no tiene forma de referencia (ej: 'hola')."""


class VersiculoNoEncontrado(BibliaError):
    """La referencia está bien escrita, pero ese versículo no existe en los datos."""
