# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 06 — Strings (texto)
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Ahora el programa ENTIENDE lo que escribe el usuario:
#   - referencias como  "  juan 3:16 "  (con espacios y minúsculas)
#   - búsqueda de palabras dentro de los versículos
# Lo NUEVO está marcado con ">>> NUEVO".
# =============================================================================

NOMBRE_APP = "Mi Biblia en Python"
VERSION_APP = 6

BIBLIA = {
    "Génesis": {
        1: {
            1: "En el principio creó Dios los cielos y la tierra.",
            2: "Y la tierra estaba desordenada y vacía, y las tinieblas estaban sobre la faz "
               "del abismo, y el Espíritu de Dios se movía sobre la faz de las aguas.",
        },
    },
    "Salmos": {
        23: {
            1: "Jehová es mi pastor; nada me faltará.",
            2: "En lugares de delicados pastos me hará descansar; Junto a aguas de reposo me pastoreará.",
            3: "Confortará mi alma; Me guiará por sendas de justicia por amor de su nombre.",
            4: "Aunque ande en valle de sombra de muerte, No temeré mal alguno, "
               "porque tú estarás conmigo; Tu vara y tu cayado me infundirán aliento.",
        },
        119: {105: "Lámpara es a mis pies tu palabra, Y lumbrera a mi camino."},
    },
    "Proverbios": {
        3: {5: "Fíate de Jehová de todo tu corazón, Y no te apoyes en tu propia prudencia."},
    },
    "Juan": {
        1: {1: "En el principio era el Verbo, y el Verbo era con Dios, y el Verbo era Dios."},
        3: {16: "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito, "
                "para que todo aquel que en él cree, no se pierda, mas tenga vida eterna."},
        11: {35: "Jesús lloró."},
        14: {6: "Jesús le dijo: Yo soy el camino, y la verdad, y la vida; "
                "nadie viene al Padre, sino por mí."},
    },
    "Filipenses": {
        4: {13: "Todo lo puedo en Cristo que me fortalece."},
    },
}


# =============================================================================
# >>> NUEVO: FUNCIONES DE TEXTO
# =============================================================================
# Los strings son INMUTABLES: ningún método cambia el original, todos
# DEVUELVEN un texto nuevo. Por eso siempre se guarda el resultado.

# str.maketrans arma una "tabla de cambios" letra por letra; .translate() la aplica.
_SIN_ACENTOS = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(texto):
    """Deja el texto en minúsculas, sin espacios sobrantes y sin acentos.

    Así "  JUAN " , "juan" y "Juan" se tratan igual, y "Génesis" == "genesis".
    """
    return texto.strip().lower().translate(_SIN_ACENTOS)


def encontrar_libro(nombre_escrito):
    """Devuelve el nombre OFICIAL del libro (como está en BIBLIA) o None."""
    buscado = normalizar(nombre_escrito)
    for libro in BIBLIA:
        if normalizar(libro) == buscado:
            return libro
    return None


def parsear_referencia(texto):
    """Convierte "juan 3:16" en la tupla ("Juan", 3, 16). Devuelve None si no entiende.

    Cómo funciona, paso a paso con "juan 3:16":
      1. rpartition(" ")  → separa por el ÚLTIMO espacio: ("juan", " ", "3:16")
         (se usa el último porque hay libros con espacio, como "1 Corintios 13:4")
      2. partition(":")   → separa "3:16" en ("3", ":", "16")
      3. isdigit()        → comprueba que sean números antes de convertir
    """
    nombre, _, resto = texto.strip().rpartition(" ")      # "_" = dato que no usaremos
    capitulo, dos_puntos, versiculo = resto.partition(":")
    libro = encontrar_libro(nombre)
    if libro and dos_puntos and capitulo.isdigit() and versiculo.isdigit():
        return libro, int(capitulo), int(versiculo)
    return None


def formatear_referencia(libro, capitulo, versiculo):
    """Devuelve la referencia en texto: 'Juan 3:16'."""
    return f"{libro} {capitulo}:{versiculo}"


def resumir(texto, largo=50):
    """Corta el texto con '...' si es largo. Usa slicing: texto[inicio:fin]."""
    if len(texto) <= largo:
        return texto
    return texto[:largo].rstrip() + "..."


def resaltar(texto, palabra):
    """Pone la palabra buscada en MAYÚSCULAS dentro del texto (sin importar acentos)."""
    resultado = texto
    inicio = 0
    objetivo = normalizar(palabra)
    while True:
        posicion = normalizar(resultado).find(objetivo, inicio)   # .find → -1 si no hay
        if posicion == -1:
            return resultado
        fin = posicion + len(objetivo)
        resultado = resultado[:posicion] + resultado[posicion:fin].upper() + resultado[fin:]
        inicio = fin


def buscar_palabra(palabra):
    """Busca la palabra en TODA la mini-Biblia. Devuelve lista de (referencia, texto)."""
    objetivo = normalizar(palabra)
    encontrados = []
    for libro, capitulos in BIBLIA.items():
        for capitulo, versiculos in capitulos.items():
            for numero, texto in versiculos.items():
                if objetivo in normalizar(texto):                 # "in" también busca en textos
                    encontrados.append((formatear_referencia(libro, capitulo, numero), texto))
    return encontrados


def mostrar_encabezado():
    print("=" * 60)
    print(NOMBRE_APP.center(60))                  # .center(60) centra el título
    print(f"versión {VERSION_APP}".center(60))
    print("=" * 60)


def mostrar_menu(nombre_usuario, total_favoritos):
    print(f"\n--- MENÚ de {nombre_usuario.title()} ---")      # .title() → "ana" → "Ana"
    print("1. Leer un capítulo")
    print("2. Ver un versículo (escribe: Juan 3:16)")
    print("3. Versículo al azar")
    print("4. Buscar una palabra")
    print("5. Ver mis favoritos")
    print("6. Guardar un favorito")
    print("0. Salir")
    print(f"(Favoritos guardados: {total_favoritos})")


def leer_capitulo(libro, capitulo):
    versiculos = BIBLIA.get(libro, {}).get(capitulo)
    if not versiculos:
        print("Ese capítulo no está en la mini-Biblia.")
        return
    print(f"\n{libro} {capitulo}")
    for numero, texto in versiculos.items():
        print(f"  {numero}. {texto}")


def buscar_versiculo(libro, capitulo, versiculo):
    return BIBLIA.get(libro, {}).get(capitulo, {}).get(versiculo)


def listar_referencias():
    referencias = []
    for libro, capitulos in BIBLIA.items():
        for capitulo, versiculos in capitulos.items():
            for numero in versiculos:
                referencias.append((libro, capitulo, numero))
    return referencias


def main():
    import random

    mostrar_encabezado()
    nombre_usuario = input("¿Cómo te llamas? ").strip()
    favoritos = []

    while True:
        mostrar_menu(nombre_usuario, len(favoritos))
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            referencia = parsear_referencia(input("Capítulo a leer (ej: Salmos 23:1): "))
            if referencia:
                leer_capitulo(referencia[0], referencia[1])
            else:
                print("No entendí la referencia. Ejemplo: Salmos 23:1")

        elif opcion == "2":
            referencia = parsear_referencia(input("Referencia: "))
            texto = buscar_versiculo(*referencia) if referencia else None
            if texto:
                print(f"\n{formatear_referencia(*referencia)}\n{texto}")
            else:
                print("No encontré ese versículo. Ejemplo: Juan 3:16")

        elif opcion == "3":
            referencia = random.choice(listar_referencias())
            print(f"\n{formatear_referencia(*referencia)}\n{buscar_versiculo(*referencia)}")

        elif opcion == "4":
            palabra = input("Palabra a buscar: ")
            if len(palabra.strip()) < 3:                       # len() también cuenta letras
                print("Escribe al menos 3 letras.")
                continue
            resultados = buscar_palabra(palabra)
            print(f"\n{len(resultados)} resultado(s) para «{palabra.strip()}»:")
            for referencia, texto in resultados:
                print(f"  {referencia.ljust(14)} {resumir(resaltar(texto, palabra), 70)}")   # .ljust alinea

        elif opcion == "5":
            if not favoritos:
                print("Aún no tienes favoritos.")
            # ", ".join(lista) une textos con un separador
            print("★ " + ", ".join(formatear_referencia(*f) for f in favoritos))

        elif opcion == "6":
            referencia = parsear_referencia(input("Referencia a guardar: "))
            if referencia is None or buscar_versiculo(*referencia) is None:
                print("Ese versículo no existe en la mini-Biblia.")
            elif referencia in favoritos:
                print("Ya estaba en tus favoritos.")
            else:
                favoritos.append(referencia)
                print("¡Guardado!")

        elif opcion == "0":
            print(f"Dios te bendiga, {nombre_usuario.title()}. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
