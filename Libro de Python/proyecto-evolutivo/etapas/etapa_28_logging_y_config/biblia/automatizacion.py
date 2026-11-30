# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 18 — Automatización
# ARCHIVO: biblia/automatizacion.py
# Tareas que el programa hace por ti: exportar, respaldar, programar y preparar correos.
# =============================================================================
#
# AUTOMATIZAR = que el programa haga trabajo repetitivo sin que lo pidas cada vez.
# Aquí usamos solo la biblioteca estándar: pathlib, shutil, zipfile, datetime, email.
# =============================================================================

from __future__ import annotations

import time
import zipfile
from collections.abc import Callable
from datetime import datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

from biblia.errores import BibliaError
from biblia.modelos import FuenteBiblia, Versiculo

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_EXPORTACIONES = RAIZ_PROYECTO / "exportaciones"
CARPETA_DATOS = RAIZ_PROYECTO / "datos_usuario"


# --- 1. Exportar a Markdown ---------------------------------------------------

def _nombre_seguro(texto: str) -> str:
    """'1 Corintios' → '1_corintios' (un nombre válido de archivo en cualquier sistema)."""
    permitido = "".join(c if c.isalnum() else "_" for c in texto.lower())
    return permitido.strip("_")


def capitulo_a_markdown(libro: str, capitulo: int, versiculos: list[Versiculo]) -> str:
    """Arma el texto Markdown de un capítulo. Función PURA: no escribe nada, solo devuelve texto."""
    lineas = [f"# {libro} {capitulo}", ""]
    for v in versiculos:
        lineas.append(f"**{v.numero}** {v.texto}")
        lineas.append("")
    return "\n".join(lineas)


def exportar_capitulo(biblia: FuenteBiblia, libro: str, capitulo: int,
                      carpeta: Path = CARPETA_EXPORTACIONES) -> Path:
    """Escribe `exportaciones/<libro>/<libro>_<cap>.md` y devuelve la ruta."""
    versiculos = biblia.capitulo(libro, capitulo)
    destino = carpeta / _nombre_seguro(libro) / f"{_nombre_seguro(libro)}_{capitulo:03d}.md"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(capitulo_a_markdown(libro, capitulo, versiculos), encoding="utf-8")
    return destino


def exportar_libro(biblia: FuenteBiblia, libro: str, carpeta: Path = CARPETA_EXPORTACIONES) -> list[Path]:
    """Exporta TODOS los capítulos de un libro (un archivo por capítulo)."""
    capitulos = sorted({v.capitulo for v in biblia.versiculos_de(libro)})
    if not capitulos:
        raise BibliaError(f"No hay capítulos para «{libro}».")
    return [exportar_capitulo(biblia, libro, c, carpeta) for c in capitulos]


# --- 2. Respaldos --------------------------------------------------------------

def respaldar_datos(origen: Path = CARPETA_DATOS, carpeta: Path = RAIZ_PROYECTO / "respaldos") -> Path:
    """Comprime `datos_usuario/` en un ZIP con fecha y hora: respaldo_20261129_153000.zip."""
    if not origen.exists() or not any(origen.iterdir()):
        raise BibliaError("Todavía no hay datos que respaldar.")
    carpeta.mkdir(parents=True, exist_ok=True)
    destino = carpeta / f"respaldo_{datetime.now():%Y%m%d_%H%M%S}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as zip_:
        for archivo in sorted(origen.rglob("*")):            # rglob = busca en subcarpetas también
            if archivo.is_file():
                zip_.write(archivo, archivo.relative_to(origen))
    return destino


def limpiar_respaldos_viejos(carpeta: Path, conservar: int = 5) -> list[Path]:
    """Borra los respaldos más antiguos y deja solo los `conservar` más recientes."""
    zips = sorted(carpeta.glob("respaldo_*.zip"))            # el nombre ordena por fecha
    sobrantes = zips[:-conservar] if conservar else zips
    for viejo in sobrantes:
        viejo.unlink()
    return sobrantes


# --- 3. Programar tareas -------------------------------------------------------

def segundos_hasta(hora: str, ahora: datetime | None = None) -> float:
    """Segundos que faltan para la próxima vez que sea `hora` ("07:30"). Si ya pasó, es mañana."""
    ahora = ahora or datetime.now()
    h, m = (int(x) for x in hora.split(":"))
    objetivo = ahora.replace(hour=h, minute=m, second=0, microsecond=0)
    if objetivo <= ahora:
        objetivo += timedelta(days=1)
    return (objetivo - ahora).total_seconds()


def ejecutar_cada_dia(hora: str, tarea: Callable[[], None], veces: int | None = None) -> None:
    """Ejecuta `tarea` todos los días a `hora`. `veces=None` → para siempre (Ctrl+C para parar).

    `Callable[[], None]` significa: "una función sin argumentos que no devuelve nada".
    Pasar funciones como argumentos es la base de la programación funcional (Etapa 14).
    """
    hechas = 0
    while veces is None or hechas < veces:
        espera = segundos_hasta(hora)
        print(f"Próxima ejecución en {espera / 3600:.1f} horas. (Ctrl+C para cancelar)")
        time.sleep(espera)
        tarea()
        hechas += 1


# --- 4. Preparar un correo (sin enviarlo) --------------------------------------

def preparar_correo(versiculo: Versiculo, destinatario: str, remitente: str = "yo@example.com") -> EmailMessage:
    """Arma un correo con el versículo. Enviarlo requeriría smtplib y credenciales."""
    correo = EmailMessage()
    correo["Subject"] = f"Versículo para ti: {versiculo.referencia}"
    correo["From"] = remitente
    correo["To"] = destinatario
    correo.set_content(f"{versiculo.referencia}\n\n{versiculo.texto}\n\n— Enviado con Mi Biblia en Python")
    # Para ENVIAR (no lo hacemos aquí porque requiere cuenta y contraseña reales):
    #   import smtplib, ssl
    #   with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context()) as s:
    #       s.login(remitente, CONTRASEÑA_DE_APLICACION)   # ¡nunca escribas contraseñas en el código!
    #       s.send_message(correo)
    return correo


def guardar_borrador(correo: EmailMessage, carpeta: Path = RAIZ_PROYECTO / "exportaciones") -> Path:
    carpeta.mkdir(parents=True, exist_ok=True)
    destino = carpeta / "borrador.eml"
    destino.write_bytes(bytes(correo))
    return destino
