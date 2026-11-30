# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 05 — Estructuras de datos
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Antes teníamos UN salmo en una lista. Ahora organizamos una MINI-BIBLIA:
# libros → capítulos → versículos, usando diccionarios, listas, tuplas y sets.
# Lo NUEVO está marcado con ">>> NUEVO".
# =============================================================================

NOMBRE_APP = "Mi Biblia en Python"
VERSION_APP = 5

# =============================================================================
# >>> NUEVO: DICCIONARIO anidado — la mini-Biblia
# =============================================================================
# Un diccionario (dict) guarda pares  clave: valor  y se consulta por clave.
#   BIBLIA["Juan"]            → los capítulos de Juan
#   BIBLIA["Juan"][3]         → los versículos del capítulo 3
#   BIBLIA["Juan"][3][16]     → el texto del versículo 16
# Aquí las claves de los capítulos y versículos son números (int).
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

# >>> NUEVO: TUPLA — como una lista, pero INMUTABLE (no se puede modificar).
# Ideal para datos que no deben cambiar, como las divisiones de la Biblia.
TESTAMENTOS = ("Antiguo Testamento", "Nuevo Testamento")

# >>> NUEVO: SET (conjunto) — colección SIN repetidos y sin orden.
LIBROS_DEL_NT = {"Juan", "Filipenses"}


# --- Funciones --------------------------------------------------------------

def formatear_referencia(libro, capitulo, versiculo):
    """Devuelve la referencia en texto: 'Juan 3:16'."""
    return f"{libro} {capitulo}:{versiculo}"


def mostrar_encabezado():
    print("=" * 60)
    print(f"{NOMBRE_APP}  ·  versión {VERSION_APP}")
    print("=" * 60)


def mostrar_menu(nombre_usuario, total_favoritos):
    print(f"\n--- MENÚ de {nombre_usuario} ---")
    print("1. Leer un capítulo")
    print("2. Ver un versículo")
    print("3. Versículo al azar")
    print("4. Ver mis favoritos")
    print("5. Guardar un favorito")
    print("0. Salir")
    print(f"(Favoritos guardados: {total_favoritos})")


def buscar_versiculo(libro, capitulo, versiculo):
    """Devuelve el texto del versículo o None si no existe.

    `.get()` es la forma SEGURA de consultar un diccionario: si la clave no
    existe devuelve el valor por defecto en vez de provocar un error (KeyError).
    """
    capitulos = BIBLIA.get(libro, {})
    versiculos = capitulos.get(capitulo, {})
    return versiculos.get(versiculo)


def leer_capitulo(libro, capitulo):
    """Muestra todos los versículos de un capítulo (o avisa si no existe)."""
    versiculos = BIBLIA.get(libro, {}).get(capitulo)
    if not versiculos:                       # dict vacío o None → "falso"
        print("Ese capítulo no está en la mini-Biblia.")
        return
    print(f"\n{libro} {capitulo}")
    # .items() entrega pares (clave, valor) para recorrer un diccionario
    for numero, texto in versiculos.items():
        print(f"  {numero}. {texto}")


def listar_referencias():
    """Devuelve una LISTA con todas las referencias disponibles."""
    referencias = []
    for libro, capitulos in BIBLIA.items():
        for capitulo, versiculos in capitulos.items():
            for numero in versiculos:
                referencias.append((libro, capitulo, numero))   # tupla (libro, cap, ver)
    return referencias


# --- Programa principal -------------------------------------------------------

def main():
    import random      # (en la Etapa 08 explicaremos bien los "imports")

    mostrar_encabezado()
    nombre_usuario = input("¿Cómo te llamas? ")

    # >>> NUEVO: lista de favoritos (se pueden agregar, quitar y reordenar).
    favoritos = []
    # >>> NUEVO: set de libros que ya visitaste (sin repetidos).
    libros_visitados = set()

    while True:
        mostrar_menu(nombre_usuario, len(favoritos))
        opcion = input("Elige una opción: ")

        if opcion == "1":
            libro = input("Libro (Génesis, Salmos, Proverbios, Juan, Filipenses): ")
            capitulo = input("Capítulo: ")
            if capitulo.isdigit():
                leer_capitulo(libro, int(capitulo))
                libros_visitados.add(libro)          # .add() en un set

        elif opcion == "2":
            libro = input("Libro: ")
            capitulo = input("Capítulo: ")
            versiculo = input("Versículo: ")
            if capitulo.isdigit() and versiculo.isdigit():
                texto = buscar_versiculo(libro, int(capitulo), int(versiculo))
                if texto:
                    print(f"\n{formatear_referencia(libro, capitulo, versiculo)}\n{texto}")
                else:
                    print("No encontré ese versículo.")

        elif opcion == "3":
            # random.choice elige un elemento al azar de una lista
            libro, capitulo, versiculo = random.choice(listar_referencias())  # "desempaquetar"
            print(f"\n{formatear_referencia(libro, capitulo, versiculo)}")
            print(buscar_versiculo(libro, capitulo, versiculo))

        elif opcion == "4":
            if not favoritos:
                print("Aún no tienes favoritos.")
            for libro, capitulo, versiculo in favoritos:       # desempaquetar tuplas
                print(f"  ★ {formatear_referencia(libro, capitulo, versiculo)}")

        elif opcion == "5":
            libro = input("Libro: ")
            capitulo = input("Capítulo: ")
            versiculo = input("Versículo: ")
            if capitulo.isdigit() and versiculo.isdigit():
                favorito = (libro, int(capitulo), int(versiculo))
                if buscar_versiculo(*favorito) is None:        # * "desparrama" la tupla
                    print("Ese versículo no existe en la mini-Biblia.")
                elif favorito in favoritos:
                    print("Ya estaba en tus favoritos.")
                else:
                    favoritos.append(favorito)                 # .append() agrega a la lista
                    print("¡Guardado!")

        elif opcion == "0":
            print(f"\nLibros que visitaste: {sorted(libros_visitados) or 'ninguno'}")
            nt = libros_visitados & LIBROS_DEL_NT               # & = intersección de sets
            print(f"De ellos, del {TESTAMENTOS[1]}: {sorted(nt) or 'ninguno'}")
            print(f"Dios te bendiga, {nombre_usuario}. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
