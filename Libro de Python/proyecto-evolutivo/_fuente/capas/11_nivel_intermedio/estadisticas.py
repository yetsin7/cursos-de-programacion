# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 11 — Nivel intermedio
# ARCHIVO: estadisticas.py
# Cuenta palabras y versículos usando comprensiones, Counter y enumerate.
# =============================================================================

from collections import Counter

import utilidades as util

# Palabras muy comunes que no aportan al análisis ("stopwords").
PALABRAS_VACIAS = {"de", "la", "el", "en", "y", "a", "que", "los", "las", "se", "su", "por",
                   "con", "al", "es", "no", "mi", "me", "tu", "un", "una", "lo", "sino", "mas"}


def palabras_de(texto):
    """Lista de palabras limpias del texto (sin signos, sin acentos, en minúsculas)."""
    limpio = util.normalizar(texto)
    # Comprensión: para cada carácter, lo dejamos si es letra o espacio; si no, espacio.
    limpio = "".join(c if c.isalpha() else " " for c in limpio)
    return limpio.split()


def frecuencia_de_palabras(biblia):
    """Counter con la cantidad de veces que aparece cada palabra (sin las vacías).

    Counter es un diccionario especializado en contar:  Counter("aab") → {a: 2, b: 1}
    """
    contador = Counter()
    for v in biblia:
        contador.update(p for p in palabras_de(v.texto) if p not in PALABRAS_VACIAS and len(p) > 2)
    return contador


def versiculos_por_libro(biblia):
    """Comprensión de DICCIONARIO: {libro: cantidad de versículos}."""
    return {libro: sum(1 for _ in biblia.versiculos_de(libro)) for libro in biblia.libros()}


def resumen(biblia, top=5):
    """Texto con las estadísticas principales (devuelve lista de líneas)."""
    lineas = [f"Total de versículos: {len(biblia)}"]

    por_libro = versiculos_por_libro(biblia)
    # sorted con key=lambda: ordena por el valor (la cantidad), de mayor a menor.
    ordenado = sorted(por_libro.items(), key=lambda par: par[1], reverse=True)
    lineas.append("Versículos por libro:")
    # enumerate numera elementos: (1, ("Salmos", 6)), (2, ...)
    for posicion, (libro, cantidad) in enumerate(ordenado, start=1):
        lineas.append(f"  {posicion}. {libro}: {cantidad}")

    lineas.append(f"Las {top} palabras más usadas:")
    # most_common(n) devuelve las n más frecuentes (lista de pares palabra, veces).
    comunes = frecuencia_de_palabras(biblia).most_common(top)
    mayor = comunes[0][1] if comunes else 1
    for palabra, veces in comunes:
        # La barra se ESCALA: la palabra más frecuente mide 20 bloques, las demás en proporción.
        barra = "█" * max(1, round(veces / mayor * 20))
        lineas.append(f"  {palabra.ljust(12)} {barra} {veces}")

    largos = sorted(biblia, key=lambda v: len(v.texto), reverse=True)[:3]
    lineas.append("Los 3 versículos más largos: " + ", ".join(v.referencia for v in largos))

    # Set por comprensión: capítulos distintos que existen.
    capitulos = {(v.libro, v.capitulo) for v in biblia}
    lineas.append(f"Capítulos distintos en la mini-Biblia: {len(capitulos)}")
    return lineas
