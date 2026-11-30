# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 08 — Módulos
# ARCHIVO: interfaz.py
# Todo lo que PIDE y MUESTRA información al usuario.
# =============================================================================
#
# Separar la interfaz de la lógica permite cambiar la forma de mostrar las
# cosas (consola → web → app móvil) sin tocar la lógica.
# =============================================================================

from datos_muestra import NOMBRE_APP, VERSION_APP
import utilidades as util


def mostrar_encabezado():
    print("=" * 60)
    print(NOMBRE_APP.center(60))
    print(f"versión {VERSION_APP}".center(60))
    print("=" * 60)


def mostrar_menu(nombre_usuario, total_favoritos):
    print(f"\n--- MENÚ de {nombre_usuario.title()} ---")
    print("1. Leer un capítulo")
    print("2. Ver un versículo (escribe: Juan 3:16)")
    print("3. Versículo al azar")
    print("4. Versículo del día")
    print("5. Buscar una palabra")
    print("6. Ver mis favoritos")
    print("7. Guardar un favorito")
    print("0. Salir")
    print(f"(Favoritos guardados: {total_favoritos})")


def pedir_texto(mensaje, minimo=1):
    """Pide un texto y repite hasta que tenga al menos `minimo` letras."""
    while True:
        respuesta = input(mensaje).strip()
        if len(respuesta) >= minimo:
            return respuesta
        print(f"  Escribe al menos {minimo} carácter(es).")


def mostrar_versiculo(referencia, texto):
    print(f"\n{util.formatear_referencia(*referencia)}\n{texto}")


def mostrar_capitulo(libro, capitulo, versiculos):
    print(f"\n{libro} {capitulo}")
    for numero, texto in versiculos.items():
        print(f"  {numero}. {texto}")


def mostrar_resultados(palabra, resultados):
    print(f"\n{len(resultados)} resultado(s) para «{palabra}»:")
    for referencia, texto in resultados:
        print(f"  {referencia.ljust(14)} {util.resumir(util.resaltar(texto, palabra), 70)}")
