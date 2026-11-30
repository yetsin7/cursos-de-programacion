# Etapa 20 — Django: la Biblia en una página web

> **Capítulo del libro:** [`20-django`](../../../20-django/)
> **Instalar:** `pip install django` · **Ejecutar:** `python -m web_django.app_django` → abre **http://127.0.0.1:8001/**

## ¿Qué cambió?

Nueva carpeta `web_django/` con una **página web completa**: inicio con versículo del día y lista de libros,
lectura de capítulos con *anterior/siguiente*, y buscador. **Reutiliza** `consulta.biblia`: la lógica no se
reescribe, solo se le pone una nueva "cara".

```
web_django/
├── app_django.py     configuración + vistas + rutas (todo en uno, para ver cómo encajan)
└── plantillas/
    ├── base.html       esqueleto común (menú, estilos)
    ├── inicio.html     {% extends "base.html" %}
    ├── capitulo.html
    └── buscar.html
```

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Framework web** | Estructura lista para construir sitios (rutas, plantillas, seguridad…) | Django |
| **Patrón MTV** | *Model–Template–View*: datos · HTML · lógica de la petición | nuestra Biblia · `plantillas/` · `leer()` |
| **Petición / respuesta** | `request` (lo que pide el navegador) → `HttpResponse` | cada vista |
| **Vista** | Función que recibe `request` y devuelve respuesta | `inicio`, `leer`, `buscar` |
| **URLconf** | Lista `urlpatterns` que conecta URLs con vistas | final del archivo |
| **Conversores de ruta** | `<str:libro>`, `<int:capitulo>` validan y convierten | `leer/<str:libro>/<int:capitulo>/` |
| **Plantilla** | HTML con `{{ variable }}` y `{% for %}` / `{% if %}` | `plantillas/*.html` |
| **Herencia de plantillas** | `{% extends %}` + `{% block %}` evita repetir HTML | `base.html` |
| **`{% url 'nombre' %}`** | Genera enlaces desde el nombre de la ruta (no se rompen si cambias la URL) | plantillas |
| **`request.GET`** | Parámetros de la URL (`?q=amor`) | `buscar()` |
| **`Http404`** | Respuesta "no encontrado" | `leer()` |
| **Escape automático** | Django neutraliza HTML peligroso (protección **XSS**) | `test_html_se_escapa_automaticamente` |
| **`Client` de pruebas** | Simula un navegador | `tests/test_django.py` |

## Para entenderlo de verdad

* **El flujo de una petición:** el navegador pide `/leer/Juan/3/` → Django busca la ruta que coincida →
  llama `leer(request, libro="Juan", capitulo=3)` → la vista pide datos a nuestra Biblia → pasa un
  **contexto** (diccionario) a la plantilla → la plantilla produce HTML → vuelve al navegador.
* **Por qué existe la capa de plantillas:** mezclar HTML dentro de Python se vuelve imposible de mantener.
  Las plantillas separan **qué mostrar** (Python) de **cómo se ve** (HTML).
* **XSS:** si alguien busca `<script>…</script>` y la página lo imprimiera tal cual, ese código correría en el
  navegador de otros usuarios. Django lo evita convirtiendo `<` en `&lt;` automáticamente; hay una prueba.
* **En un proyecto real** usarías `django-admin startproject`, apps con modelos (`models.py`) y migraciones,
  el panel de administración, autenticación y formularios. Aquí, a propósito, no necesitamos modelos:
  los datos ya están en SQLite y los lee nuestro repositorio. El capítulo del libro cubre el proyecto completo.
* **`DEBUG=True` y `SECRET_KEY` visibles** son solo para aprender. En producción: `DEBUG=False`, clave en una
  variable de entorno, `ALLOWED_HOSTS` real y un servidor como gunicorn.

## Practica

1. Agrega una ruta `/azar/` con una vista que muestre un versículo al azar.
2. Cambia los colores en `base.html` y recarga.
3. Agrega una plantilla `404.html` personalizada (Django la usa cuando `DEBUG=False`).

## ¿Qué agregamos en la Etapa 21?

**FastAPI:** una API moderna con validación automática, documentación interactiva y modelos tipados
(¡nuestros type hints de la Etapa 14 por fin hacen magia!).
