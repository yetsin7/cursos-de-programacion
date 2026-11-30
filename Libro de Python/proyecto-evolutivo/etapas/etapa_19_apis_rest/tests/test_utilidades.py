# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 15 — Testing
# ARCHIVO: tests/test_utilidades.py   (estilo unittest: viene con Python)
# =============================================================================
#
# Una PRUEBA (test) es código que llama a tu código con datos conocidos y
# comprueba que el resultado sea el esperado. Si luego cambias algo y se rompe,
# la prueba te avisa AL INSTANTE.
#
# Ejecutar ESTE archivo (desde la carpeta de la etapa; los demás usan pytest):
#       python -m unittest tests.test_utilidades -v
#
# Estructura de una prueba (patrón AAA):  Arrange (preparar) · Act (actuar) · Assert (verificar)

import unittest

from biblia import utilidades as util


class PruebasNormalizar(unittest.TestCase):
    """Cada método que empieza con test_ es UNA prueba."""

    def test_quita_acentos_y_mayusculas(self):
        self.assertEqual(util.normalizar("  GÉNESIS "), "genesis")

    def test_es_idempotente(self):
        # Normalizar dos veces da lo mismo que una.
        una = util.normalizar("Éxodo")
        self.assertEqual(util.normalizar(una), una)


class PruebasFormato(unittest.TestCase):
    def test_referencia(self):
        self.assertEqual(util.formatear_referencia("Juan", 3, 16), "Juan 3:16")

    def test_resumir_no_corta_si_es_corto(self):
        self.assertEqual(util.resumir("hola", 50), "hola")

    def test_resumir_corta_con_puntos_suspensivos(self):
        resultado = util.resumir("a" * 100, 10)
        self.assertEqual(resultado, "a" * 10 + "...")

    def test_resaltar_ignora_acentos(self):
        self.assertEqual(util.resaltar("Génesis y más", "genesis"), "GÉNESIS y más")


if __name__ == "__main__":
    unittest.main()
