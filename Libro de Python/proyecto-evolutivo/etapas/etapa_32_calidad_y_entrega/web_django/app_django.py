# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 20 — Django
# ARCHIVO: web_django/app_django.py
# La Biblia como PÁGINA WEB con Django, en un solo archivo (versión "micro").
# =============================================================================
#
# Django es un framework web completo. Un proyecto normal reparte el código en muchos
# archivos (settings.py, urls.py, views.py...). Aquí los juntamos en uno para ver
# CÓMO ENCAJAN las piezas:
#
#   Navegador → URL ──(urls)──► VISTA ──(consulta nuestra Biblia)──► PLANTILLA HTML → respuesta
#               "/leer/Juan/3/"   leer()                              capitulo.html
#
# Instalar:   pip install django
# Ejecutar (desde la carpeta de la etapa):    python -m web_django.app_django
# Abrir:      http://127.0.0.1:8001/
# =============================================================================

from pathlib import Path

from django.conf import settings

# --- 1. CONFIGURACIÓN (en un proyecto grande vive en settings.py) -----------------
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="solo-para-aprender-no-usar-en-produccion",   # firma cookies; en producción va en una variable de entorno
        ALLOWED_HOSTS=["127.0.0.1", "localhost", "testserver"],
        ROOT_URLCONF=__name__,                                   # "las rutas están en ESTE archivo"
        TEMPLATES=[{
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [Path(__file__).parent / "plantillas"],      # dónde están los .html
        }],
        INSTALLED_APPS=[],
        USE_TZ=True,
    )

import django

django.setup()

from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import path

from biblia import consulta
from biblia.errores import BibliaError


# --- 2. VISTAS: funciones que reciben una petición y devuelven una respuesta -------------
def inicio(request):
    """Página principal: versículo del día + lista de libros."""
    return render(request, "inicio.html", {
        "versiculo": consulta.versiculo_del_dia(),
        "libros": consulta.biblia.libros(),
    })


def leer(request, libro, capitulo):
    """Muestra un capítulo. `libro` y `capitulo` vienen de la URL."""
    try:
        versiculos = consulta.biblia.capitulo(libro, capitulo)
    except BibliaError as error:
        raise Http404(str(error)) from error   # Django muestra su página 404
    return render(request, "capitulo.html", {
        "libro": libro, "capitulo": capitulo, "versiculos": versiculos,
        "anterior": capitulo - 1 if capitulo > 1 else None,
        "siguiente": capitulo + 1,
    })


def buscar(request):
    """Busca una palabra. Lee el parámetro ?q= de la URL (request.GET)."""
    texto = request.GET.get("q", "").strip()
    resultados, mensaje = [], ""
    if texto:
        if len(texto) < 3:
            mensaje = "Escribe al menos 3 letras."
        else:
            resultados = consulta.biblia.buscar(texto)
    return render(request, "buscar.html", {
        "texto": texto, "mensaje": mensaje,
        "total": len(resultados), "resultados": resultados[:50],
    })


def salud(request):
    """Ruta técnica para comprobar que el servidor vive (la usan los despliegues)."""
    return HttpResponse("ok", content_type="text/plain")


# --- 3. URLS: qué dirección llama a qué vista ------------------------------------------
urlpatterns = [
    path("", inicio, name="inicio"),
    path("leer/<str:libro>/<int:capitulo>/", leer, name="leer"),    # <int:...> valida y convierte
    path("buscar/", buscar, name="buscar"),
    path("salud/", salud),
]


if __name__ == "__main__":
    from django.core.management import execute_from_command_line

    execute_from_command_line(["app_django", "runserver", "127.0.0.1:8001", "--noreload"])
