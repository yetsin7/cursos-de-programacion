# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 19 — APIs REST
# ARCHIVO: biblia/servidor_http.py
# Una API REST mínima (solo biblioteca estándar) que sirve la Biblia en JSON.
# =============================================================================
#
# Una API REST es un "mesero" de datos: otros programas (una app, una web) le piden
# cosas por HTTP y ella responde en JSON.
#
#   GET /api/libros                       → lista de libros
#   GET /api/versiculo/Juan/3/16          → un versículo
#   GET /api/capitulo/Salmos/23           → todos los versículos de un capítulo
#   GET /api/buscar?q=amor&limite=5       → búsqueda
#
# Ejecutar el servidor:      python -m biblia.servidor_http
# Probarlo en el navegador:  http://127.0.0.1:8000/api/versiculo/Juan/3/16
#
# (En la Etapa 21 haremos lo mismo con FastAPI en muchas menos líneas.)
# =============================================================================

from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

from biblia.errores import BibliaError, VersiculoNoEncontrado
from biblia.modelos import FuenteBiblia, Versiculo


def a_json(v: Versiculo) -> dict:
    """Un Versiculo (objeto) → diccionario (se puede convertir a JSON)."""
    return {"libro": v.libro, "capitulo": v.capitulo, "numero": v.numero,
            "referencia": v.referencia, "texto": v.texto}


def crear_manejador(biblia: FuenteBiblia):
    """Fábrica: devuelve una clase manejadora que usa la Biblia indicada (closure)."""

    class Manejador(BaseHTTPRequestHandler):
        def _responder(self, codigo: int, datos: dict | list) -> None:
            cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self) -> None:            # se llama automáticamente para cada petición GET
            url = urlparse(self.path)
            partes = [unquote(p) for p in url.path.strip("/").split("/")]   # "%20" → " "
            consulta = parse_qs(url.query)
            try:
                self._responder(HTTPStatus.OK, self._resolver(partes, consulta))
            except VersiculoNoEncontrado as error:
                self._responder(HTTPStatus.NOT_FOUND, {"error": str(error)})       # 404
            except (BibliaError, ValueError) as error:
                self._responder(HTTPStatus.BAD_REQUEST, {"error": str(error)})     # 400

        def _resolver(self, partes: list[str], consulta: dict):
            if partes[:2] == ["api", "libros"]:
                return biblia.libros()
            if partes[:2] == ["api", "versiculo"] and len(partes) == 5:
                return a_json(biblia.obtener(partes[2], int(partes[3]), int(partes[4])))
            if partes[:2] == ["api", "capitulo"] and len(partes) == 4:
                return [a_json(v) for v in biblia.capitulo(partes[2], int(partes[3]))]
            if partes[:2] == ["api", "buscar"]:
                texto = consulta.get("q", [""])[0]
                if len(texto) < 3:
                    raise BibliaError("El parámetro q debe tener al menos 3 letras.")
                limite = int(consulta.get("limite", ["20"])[0])
                resultados = biblia.buscar(texto)
                return {"total": len(resultados), "resultados": [a_json(v) for v in resultados[:limite]]}
            raise VersiculoNoEncontrado("Ruta desconocida.")

        def log_message(self, formato, *args) -> None:   # silencia el log por defecto
            pass

    return Manejador


def crear_servidor(biblia: FuenteBiblia, host: str = "127.0.0.1", puerto: int = 8000) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, puerto), crear_manejador(biblia))


if __name__ == "__main__":
    from biblia import consulta

    servidor = crear_servidor(consulta.biblia)
    print("API lista en http://127.0.0.1:8000/api/libros   (Ctrl+C para detener)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        servidor.server_close()
