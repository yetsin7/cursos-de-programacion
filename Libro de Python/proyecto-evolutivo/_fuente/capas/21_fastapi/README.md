# Etapa 21 — FastAPI: una API moderna con documentación automática

> **Capítulo del libro:** [`21-fastapi`](../../../21-fastapi/)
> **Instalar:** `pip install fastapi uvicorn httpx`
> **Ejecutar:** `uvicorn api_fastapi.app:app --reload --port 8002` → abre **http://127.0.0.1:8002/docs**

## ¿Qué cambió?

Nueva carpeta `api_fastapi/`. Misma idea que la Etapa 19, pero ahora:

* La **documentación interactiva** aparece sola en `/docs` (puedes probar cada ruta desde el navegador).
* La **validación** es automática: `/versiculos/Juan/abc/16` → `422` sin escribir una línea.
* Hay **CRUD** de marcadores: `POST` (crear), `GET` (listar), `DELETE` (borrar).

| Etapa 19 (`http.server`) | Etapa 21 (FastAPI) |
|---|---|
| ~60 líneas de enrutado y JSON a mano | Un decorador `@app.get(...)` por ruta |
| Validar `int(...)` y capturar errores | Los **type hints** validan solos |
| Sin documentación | `/docs` y `/openapi.json` automáticos |
| Códigos de estado manuales | `status_code=201`, `HTTPException` |

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Decoradores de ruta** | `@app.get("/libros")` conecta una URL con una función | cada ruta |
| **Parámetros de ruta** | `{libro}` en la URL llega como argumento tipado | `ver_versiculo` |
| **Parámetros de consulta** | Argumentos que no están en la ruta (`?q=amor`) | `buscar` |
| **Pydantic `BaseModel`** | Clases que **validan** datos y los convierten | `MarcadorIn`, `VersiculoOut` |
| **`Field(ge=1, min_length=…)`** | Reglas de validación declarativas | `MarcadorIn` |
| **`Literal["favorito","nota"]`** | Solo se aceptan esos valores | `tipo` |
| **`response_model`** | Forma de la respuesta (filtra y documenta) | cada ruta |
| **Códigos de estado** | `201` creado · `204` sin contenido · `404` · `409` conflicto · `422` datos inválidos | `crear_marcador` |
| **`HTTPException`** | Responder un error HTTP con mensaje | varias rutas |
| **Inyección de dependencias (`Depends`)** | FastAPI entrega lo que la ruta necesita | `obtener_biblia` |
| **`dependency_overrides`** | En pruebas, sustituir dependencias | `test_fastapi.py` |
| **OpenAPI** | Estándar que describe la API (otros programas pueden generar clientes) | `/openapi.json` |

## Para entenderlo de verdad

* **Los type hints dejan de ser decoración.** En la Etapa 14 dijimos que Python no los verifica al ejecutar.
  FastAPI y Pydantic **sí los leen** para validar, convertir y documentar. Es la mejor demostración de por qué
  vale la pena escribirlos.
* **Dos modelos para lo mismo (`In` y `Out`):** lo que recibes del cliente (`MarcadorIn`) y lo que le devuelves
  (`MarcadorOut`) casi nunca son idénticos. Separarlos evita filtrar datos internos y permite validar distinto.
* **`422` ≠ `400` ≠ `404`:** `422` = los datos no cumplen el formato; `404` = el recurso no existe; `409` =
  choca con el estado actual (duplicado). Usar el código correcto hace tu API predecible.
* **Inyección de dependencias = flexibilidad:** la ruta no crea su Biblia ni su archivo; los **recibe**. En las
  pruebas los reemplazamos por una Biblia pequeña y una carpeta temporal **sin modificar el código de la ruta**.
* **`async`:** FastAPI también admite `async def` para atender muchas peticiones a la vez (lo veremos en la
  Etapa 27). Aquí usamos `def` normal porque accedemos a SQLite, que es bloqueante.

## Practica

1. Abre `/docs`, expande `GET /buscar`, pulsa **Try it out** y busca "pastor".
2. Agrega `GET /azar` que devuelva un versículo al azar con `response_model=VersiculoOut`.
3. Agrega a `MarcadorIn` un campo `color: str = "amarillo"` y observa cómo cambia la documentación.

## ¿Qué agregamos en la Etapa 22?

**Data science:** con `pandas` analizaremos la Biblia como datos: palabras más frecuentes por libro,
comparación Antiguo/Nuevo Testamento y gráficos con `matplotlib`.
