# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 19 — APIs REST
# ARCHIVO: biblia/cliente_api.py
# Un CLIENTE: consume la API (la nuestra o cualquier otra con el mismo formato).
# =============================================================================
#
# Necesita:  pip install requests
# Uso:       cliente = ClienteBiblia("http://127.0.0.1:8000"); cliente.versiculo("Juan", 3, 16)

from __future__ import annotations

import time

from biblia.errores import BibliaError, VersiculoNoEncontrado
from biblia.modelos import Versiculo


class ErrorDeRed(BibliaError):
    """No se pudo hablar con el servidor."""


class ClienteBiblia:
    def __init__(self, base: str, tiempo_maximo: float = 5.0, reintentos: int = 2) -> None:
        import requests                                # import aquí: solo si se usa el cliente
        self._requests = requests
        self.base = base.rstrip("/")
        self.tiempo_maximo = tiempo_maximo
        self.reintentos = reintentos
        # Session reutiliza la conexión entre peticiones (más rápido) y comparte cabeceras.
        self._sesion = requests.Session()
        self._sesion.headers["Accept"] = "application/json"

    def _get(self, ruta: str, **parametros):
        """GET con reintentos. Solo reintenta errores DE RED, no errores 404/400."""
        url = f"{self.base}{ruta}"
        for intento in range(self.reintentos + 1):
            try:
                respuesta = self._sesion.get(url, params=parametros, timeout=self.tiempo_maximo)
                break
            except self._requests.RequestException as error:
                if intento == self.reintentos:
                    raise ErrorDeRed(f"No pude conectar con {url}: {error}") from error
                time.sleep(0.2 * 2 ** intento)         # espera exponencial: 0.2s, 0.4s, 0.8s...
        # Traducimos códigos de estado HTTP a nuestras excepciones:
        if respuesta.status_code == 404:
            raise VersiculoNoEncontrado(respuesta.json().get("error", "No encontrado"))
        if respuesta.status_code >= 400:
            raise BibliaError(respuesta.json().get("error", f"Error {respuesta.status_code}"))
        return respuesta.json()

    @staticmethod
    def _a_versiculo(datos: dict) -> Versiculo:
        return Versiculo(datos["libro"], datos["capitulo"], datos["numero"], datos["texto"])

    def libros(self) -> list[str]:
        return self._get("/api/libros")

    def versiculo(self, libro: str, capitulo: int, numero: int) -> Versiculo:
        return self._a_versiculo(self._get(f"/api/versiculo/{libro}/{capitulo}/{numero}"))

    def capitulo(self, libro: str, capitulo: int) -> list[Versiculo]:
        return [self._a_versiculo(d) for d in self._get(f"/api/capitulo/{libro}/{capitulo}")]

    def buscar(self, texto: str, limite: int = 20) -> list[Versiculo]:
        datos = self._get("/api/buscar", q=texto, limite=limite)
        return [self._a_versiculo(d) for d in datos["resultados"]]
