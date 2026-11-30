# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 27 — Concurrencia
# ARCHIVO: interfaz.py
# Mostrar y pedir información (ahora trabaja con objetos).
# =============================================================================

from biblia import presentacion
from biblia import __version__, ETAPA
from biblia.datos_muestra import NOMBRE_APP
from biblia import utilidades as util


def mostrar_encabezado():
    print("=" * 60)
    print(NOMBRE_APP.center(60))
    print(f"versión {__version__} · etapa {ETAPA}".center(60))
    print("=" * 60)


def mostrar_menu(nombre_usuario, total_marcadores):
    print(f"\n--- MENÚ de {nombre_usuario.title()} ---")
    print("1. Leer un capítulo")
    print("2. Ver un versículo (escribe: Juan 3:16)")
    print("3. Versículo al azar")
    print("4. Versículo del día")
    print("5. Buscar una palabra")
    print("6. Ver mis marcadores")
    print("7. Guardar un favorito")
    print("8. Escribir una nota")
    print("9. Exportar marcadores a CSV")
    print("10. Estadísticas")
    print("11. Mi plan de lectura")
    print("12. Devocional del día (importado de una página HTML)")
    print("13. Exportar un capítulo o libro a Markdown")
    print("14. Respaldar mis datos (ZIP)")
    print("15. Análisis de datos (pandas)")
    print("16. Versículos parecidos (machine learning)")
    print("17. Asistente de estudio (IA con RAG)")
    print("18. Contar una palabra: secuencial vs hilos vs procesos")
    print("0. Salir")
    print(f"(Marcadores: {total_marcadores})")


def pedir_texto(mensaje, minimo=1):
    while True:
        respuesta = input(mensaje).strip()
        if len(respuesta) >= minimo:
            return respuesta
        print(f"  Escribe al menos {minimo} carácter(es).")


def mostrar_versiculo(versiculo):
    # >>> NUEVO: delega en presentacion.py (que usa "rich" si está instalada).
    presentacion.mostrar_versiculo(versiculo.referencia, versiculo.texto)


def mostrar_capitulo(versiculos):
    primero = versiculos[0]
    print(f"\n{primero.libro} {primero.capitulo}")
    for v in versiculos:
        print(f"  {v.numero}. {v.texto}")


def mostrar_resultados(palabra, versiculos, maximo=15):
    """Muestra los primeros `maximo` resultados (con la Biblia completa pueden ser cientos)."""
    print(f"\n{len(versiculos)} resultado(s) para «{palabra}»:")
    for v in versiculos[:maximo]:                       # slicing: solo los primeros
        print(f"  {v.referencia.ljust(14)} {util.resumir(util.resaltar(v.texto, palabra), 70)}")
    if len(versiculos) > maximo:
        print(f"  … y {len(versiculos) - maximo} más.")
