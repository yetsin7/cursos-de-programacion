# Etapa 19 — APIs REST: servidor y cliente

> **Capítulo del libro:** [`19-apis-rest`](../../../19-apis-rest/)
> **Servidor:** `python -m biblia.servidor_http` → abre `http://127.0.0.1:8000/api/versiculo/Juan/3/16`
> **Cliente:** `pip install requests`, y en otra terminal: `python -c "from biblia.cliente_api import ClienteBiblia as C; print(C('http://127.0.0.1:8000').versiculo('Juan',3,16))"`

## ¿Qué cambió?

El programa ya no solo vive en tu consola: ahora **cualquier otro programa** puede pedirle versículos.
Dos módulos nuevos:

* `servidor_http.py` — el **servidor**: responde en JSON a peticiones HTTP.
* `cliente_api.py` — el **cliente**: pide datos a un servidor y los convierte en objetos `Versiculo`.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **API** | Interfaz para que programas hablen con programas | todo |
| **REST** | Estilo de API: recursos con URLs (`/api/versiculo/Juan/3/16`) y verbos HTTP | rutas |
| **Verbos HTTP** | `GET` leer · `POST` crear · `PUT/PATCH` modificar · `DELETE` borrar | `do_GET` |
| **Códigos de estado** | `200` OK · `400` petición mala · `404` no existe · `500` error del servidor | `_responder` |
| **JSON** | Formato de intercambio: `json.dumps` / `json.loads` | `a_json` |
| **Parámetros de ruta y de consulta** | `/capitulo/Salmos/23` vs `/buscar?q=amor&limite=5` | `_resolver` |
| **`urllib.parse`** | Separar y decodificar URLs (`%20` → espacio) | `do_GET` |
| **`requests.Session`** | Reutiliza conexiones y cabeceras | `ClienteBiblia` |
| **Timeout y reintentos** | No esperar para siempre; reintentar fallos de red | `_get` |
| **Espera exponencial** | 0.2 s, 0.4 s, 0.8 s… entre reintentos | `_get` |
| **Pruebas de integración** | Servidor real + cliente real, en un puerto libre (`puerto=0`) | `test_api.py` |

## Para entenderlo de verdad

* **El código de estado es parte del contrato.** `404` significa "ese recurso no existe", `400` "tu petición
  está mal hecha". El cliente los traduce a **excepciones propias** (`VersiculoNoEncontrado`, `BibliaError`),
  así el resto del programa no necesita saber nada de HTTP.
* **Reintenta solo lo que tiene sentido:** un fallo de red puede ser pasajero (reintenta); un `404` nunca va a
  dejar de ser `404` (no reintentes).
* **Una API es un contrato.** Mientras `/api/versiculo/Juan/3/16` siga devolviendo los mismos campos, puedes
  cambiar **todo** lo de adentro (de SQLite a otra cosa) y los clientes no se enteran.
* **Servidor "de juguete":** `http.server` sirve para aprender cómo funciona HTTP por dentro. Para algo real
  usarás un framework (Etapa 20 y 21) que agrega validación, documentación automática, seguridad y rendimiento.
* **Seguridad:** esta API solo **lee** datos públicos. Cuando una API modifica datos necesita **autenticación**
  (quién eres) y **autorización** (qué puedes hacer): tokens, claves de API, OAuth.

## Practica

1. Con el servidor corriendo, abre `http://127.0.0.1:8000/api/buscar?q=pastor&limite=3` en el navegador.
2. Agrega el endpoint `GET /api/azar` que devuelva un versículo al azar.
3. Usa `curl -i http://127.0.0.1:8000/api/versiculo/Juan/99/1` y mira el código `404` en las cabeceras.

## ¿Qué agregamos en la Etapa 20?

**Django:** nuestra Biblia tendrá una **página web** con plantillas, vistas y rutas.
