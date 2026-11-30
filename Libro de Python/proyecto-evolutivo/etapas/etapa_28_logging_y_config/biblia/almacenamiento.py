# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 28 — Logging y configuración
# ARCHIVO: almacenamiento.py
# Guardar y cargar los marcadores en disco (JSON) y exportarlos (CSV).
# =============================================================================
#
# Hasta ahora todo vivía en MEMORIA y se perdía al cerrar el programa.
# Con archivos los datos PERSISTEN.
#
#   pathlib.Path   → rutas de archivos que funcionan en Windows, Mac y Linux
#   with open(...) → abre un archivo y GARANTIZA que se cierre al terminar
#   json           → formato de texto para guardar listas y diccionarios
#   csv            → formato de tabla que abre Excel
# =============================================================================

import csv
import json
import logging
from pathlib import Path

from biblia.errores import BibliaError
from biblia.marcadores import ColeccionMarcadores, Favorito, Nota

# biblia/<este archivo> → sube dos niveles hasta la carpeta del proyecto.
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

# Path(__file__) es la ruta de ESTE archivo; .parent es su carpeta.
# El operador "/" une partes de una ruta (¡no es una división!).
log = logging.getLogger(__name__)
CARPETA_DATOS = RAIZ_PROYECTO / "datos_usuario"
ARCHIVO_MARCADORES = CARPETA_DATOS / "marcadores.json"
ARCHIVO_EXPORTACION = CARPETA_DATOS / "marcadores.csv"


def guardar_marcadores(marcadores, ruta=ARCHIVO_MARCADORES):
    """Guarda la colección completa en un archivo JSON."""
    ruta.parent.mkdir(parents=True, exist_ok=True)     # crea la carpeta si falta
    datos = [m.a_dict() for m in marcadores]
    # "w" = write (escribir; reemplaza el contenido). encoding evita problemas con tildes.
    with open(ruta, "w", encoding="utf-8") as archivo:
        # ensure_ascii=False conserva las tildes legibles; indent=2 lo hace bonito.
        json.dump(datos, archivo, ensure_ascii=False, indent=2)


def cargar_marcadores(biblia, ruta=ARCHIVO_MARCADORES):
    """Lee el archivo JSON y reconstruye los OBJETOS. Si no existe, devuelve una colección vacía."""
    coleccion = ColeccionMarcadores()
    if not ruta.exists():                               # primera vez: no hay archivo aún
        return coleccion

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:   # "r" = read (leer)
            datos = json.load(archivo)
    except json.JSONDecodeError:
        # El archivo está dañado: lo apartamos para no perderlo y empezamos de cero.
        respaldo = ruta.with_suffix(".dañado.json")
        ruta.replace(respaldo)
        log.warning("El archivo de marcadores estaba dañado. Lo guardé como %s.", respaldo.name)
        return coleccion

    for fila in datos:
        try:
            versiculo = biblia.obtener(fila["libro"], fila["capitulo"], fila["numero"])
            if fila["tipo"] == "Nota":
                coleccion.agregar(Nota(versiculo, fila["nota"]))
            else:
                coleccion.agregar(Favorito(versiculo))
        except (BibliaError, KeyError):
            log.warning("Ignoré una fila inválida de marcadores: %r", fila)
            continue            # una fila inválida no debe impedir cargar las demás
    return coleccion


def exportar_csv(marcadores, ruta=ARCHIVO_EXPORTACION):
    """Exporta los marcadores a CSV (se abre con Excel). Devuelve la ruta creada."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    # newline="" evita líneas en blanco extra en Windows (recomendación oficial del módulo csv).
    # utf-8-sig agrega una marca que hace que Excel muestre bien las tildes.
    with open(ruta, "w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["tipo", "referencia", "texto del versículo", "nota"])
        for m in marcadores:
            datos = m.a_dict()
            escritor.writerow([datos["tipo"], m.versiculo.referencia, m.versiculo.texto,
                               datos.get("nota", "")])
    return ruta
