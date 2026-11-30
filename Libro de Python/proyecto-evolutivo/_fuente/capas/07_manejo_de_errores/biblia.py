# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 07 — Manejo de errores
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Hasta ahora, escribir algo inesperado (letras donde van números, un libro que
# no existe...) podía romper el programa. Ahora lo hacemos ROBUSTO:
# los errores se detectan, se explican y el programa sigue funcionando.
# Lo NUEVO está marcado con ">>> NUEVO".
# =============================================================================

NOMBRE_APP = "Mi Biblia en Python"
VERSION_APP = 7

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
# >>> NUEVO: EXCEPCIONES PROPIAS
# =============================================================================
# Una excepción es un "aviso de error" que interrumpe el programa si nadie lo
# atiende. Podemos crear las nuestras heredando de Exception: así los errores
# de NUESTRO programa tienen nombre propio y se distinguen de los demás.

class BibliaError(Exception):
    """Error base de este programa: todos nuestros errores heredan de aquí."""


class ReferenciaInvalida(BibliaError):
    """El texto escrito no tiene forma de referencia (ej: 'hola')."""


class VersiculoNoEncontrado(BibliaError):
    """La referencia está bien escrita, pero ese versículo no existe en los datos."""


# =============================================================================
# FUNCIONES DE TEXTO  (de la Etapa 06, ahora LANZAN errores con `raise`)
# =============================================================================
_SIN_ACENTOS = str.maketrans("áéíóúüñ", "aeiouun")


def normalizar(texto):
    return texto.strip().lower().translate(_SIN_ACENTOS)


def encontrar_libro(nombre_escrito):
    """Devuelve el nombre oficial del libro; si no existe, LANZA VersiculoNoEncontrado."""
    buscado = normalizar(nombre_escrito)
    for libro in BIBLIA:
        if normalizar(libro) == buscado:
            return libro
    # >>> NUEVO: raise → lanza el error. Antes devolvíamos None y había que
    # acordarse de revisarlo en cada llamada; un error NO se puede ignorar sin querer.
    raise VersiculoNoEncontrado(f"No tengo el libro «{nombre_escrito.strip()}».")


def parsear_referencia(texto):
    """Convierte "juan 3:16" en ("Juan", 3, 16) o lanza ReferenciaInvalida."""
    nombre, _, resto = texto.strip().rpartition(" ")
    capitulo, dos_puntos, versiculo = resto.partition(":")
    if not (nombre and dos_puntos and capitulo.isdigit() and versiculo.isdigit()):
        raise ReferenciaInvalida(f"«{texto.strip()}» no parece una referencia. Ejemplo: Juan 3:16")
    return encontrar_libro(nombre), int(capitulo), int(versiculo)


def buscar_versiculo(libro, capitulo, versiculo):
    """Devuelve el texto o LANZA VersiculoNoEncontrado."""
    try:
        return BIBLIA[libro][capitulo][versiculo]       # [] lanza KeyError si falta algo
    except KeyError:
        # Traducimos el error técnico (KeyError) a uno entendible por el usuario.
        raise VersiculoNoEncontrado(
            f"{libro} {capitulo}:{versiculo} no está en la mini-Biblia."
        ) from None


def formatear_referencia(libro, capitulo, versiculo):
    return f"{libro} {capitulo}:{versiculo}"


def resumir(texto, largo=50):
    if len(texto) <= largo:
        return texto
    return texto[:largo].rstrip() + "..."


def resaltar(texto, palabra):
    resultado, inicio, objetivo = texto, 0, normalizar(palabra)
    while True:
        posicion = normalizar(resultado).find(objetivo, inicio)
        if posicion == -1:
            return resultado
        fin = posicion + len(objetivo)
        resultado = resultado[:posicion] + resultado[posicion:fin].upper() + resultado[fin:]
        inicio = fin


def buscar_palabra(palabra):
    objetivo = normalizar(palabra)
    encontrados = []
    for libro, capitulos in BIBLIA.items():
        for capitulo, versiculos in capitulos.items():
            for numero, texto in versiculos.items():
                if objetivo in normalizar(texto):
                    encontrados.append((formatear_referencia(libro, capitulo, numero), texto))
    return encontrados


def listar_referencias():
    return [(l, c, v) for l, caps in BIBLIA.items() for c, vs in caps.items() for v in vs]


# =============================================================================
# >>> NUEVO: leer datos con validación
# =============================================================================
def pedir_texto(mensaje, minimo=1):
    """Pide un texto y repite la pregunta hasta que tenga al menos `minimo` letras."""
    while True:
        respuesta = input(mensaje).strip()
        if len(respuesta) >= minimo:
            return respuesta
        print(f"  Escribe al menos {minimo} carácter(es).")


def pedir_entero(mensaje, minimo, maximo):
    """Pide un número entero dentro de un rango. Maneja el ValueError de int()."""
    while True:
        try:
            numero = int(input(mensaje))          # int("abc") lanza ValueError
        except ValueError:
            print("  Eso no es un número entero. Intenta otra vez.")
            continue
        if minimo <= numero <= maximo:
            return numero
        print(f"  Debe estar entre {minimo} y {maximo}.")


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
    print("4. Buscar una palabra")
    print("5. Ver mis favoritos")
    print("6. Guardar un favorito")
    print("0. Salir")
    print(f"(Favoritos guardados: {total_favoritos})")


def leer_capitulo(libro, capitulo):
    versiculos = BIBLIA.get(libro, {}).get(capitulo)
    if not versiculos:
        raise VersiculoNoEncontrado(f"{libro} {capitulo} no está en la mini-Biblia.")
    print(f"\n{libro} {capitulo}")
    for numero, texto in versiculos.items():
        print(f"  {numero}. {texto}")


# =============================================================================
# >>> NUEVO: try / except / else / finally
# =============================================================================
def ejecutar_opcion(opcion, favoritos):
    """Ejecuta UNA opción del menú. Puede lanzar BibliaError; main() lo atrapa."""
    import random

    if opcion == "1":
        libro, capitulo, _ = parsear_referencia(input("Capítulo a leer (ej: Salmos 23:1): "))
        leer_capitulo(libro, capitulo)

    elif opcion == "2":
        referencia = parsear_referencia(input("Referencia: "))
        print(f"\n{formatear_referencia(*referencia)}\n{buscar_versiculo(*referencia)}")

    elif opcion == "3":
        referencia = random.choice(listar_referencias())
        print(f"\n{formatear_referencia(*referencia)}\n{buscar_versiculo(*referencia)}")

    elif opcion == "4":
        palabra = pedir_texto("Palabra a buscar (mínimo 3 letras): ", minimo=3)
        resultados = buscar_palabra(palabra)
        print(f"\n{len(resultados)} resultado(s) para «{palabra}»:")
        for referencia, texto in resultados:
            print(f"  {referencia.ljust(14)} {resumir(resaltar(texto, palabra), 70)}")

    elif opcion == "5":
        print("★ " + ", ".join(formatear_referencia(*f) for f in favoritos) if favoritos
              else "Aún no tienes favoritos.")

    elif opcion == "6":
        referencia = parsear_referencia(input("Referencia a guardar: "))
        buscar_versiculo(*referencia)               # si no existe, lanza el error
        if referencia in favoritos:
            print("Ya estaba en tus favoritos.")
        else:
            favoritos.append(referencia)
            print("¡Guardado!")
    else:
        print("Opción no válida. Intenta de nuevo.")


def main():
    mostrar_encabezado()
    nombre_usuario = pedir_texto("¿Cómo te llamas? ")
    favoritos = []
    acciones_ok = 0          # cuántas opciones terminaron sin error
    acciones_total = 0       # cuántas se intentaron

    while True:
        mostrar_menu(nombre_usuario, len(favoritos))
        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            break
        try:
            # try: intenta ejecutar el bloque. Si algo lanza un error...
            ejecutar_opcion(opcion, favoritos)
        except BibliaError as error:
            # ...except: lo atrapa aquí en vez de romper el programa.
            # Atrapamos BibliaError (nuestro error base): cubre ReferenciaInvalida y VersiculoNoEncontrado.
            print(f"⚠ {error}")
        except KeyboardInterrupt:
            # Ctrl+C: salida limpia en vez de un montón de texto rojo.
            print("\n(Interrumpido)")
            break
        else:
            # else: se ejecuta SOLO si el try NO lanzó ningún error.
            acciones_ok += 1
        finally:
            # finally: se ejecuta SIEMPRE (haya error o no). Útil para "limpiar"
            # o para llevar cuentas, como aquí.
            acciones_total += 1

    print(f"Acciones correctas: {acciones_ok} de {acciones_total}.")
    print(f"Dios te bendiga, {nombre_usuario.title()}. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
