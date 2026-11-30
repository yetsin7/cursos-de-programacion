# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 04 — Funciones
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# En la Etapa 03 todo estaba en un bloque gigante. Ahora cada tarea es una
# FUNCIÓN: un bloque con nombre que se escribe una vez y se usa muchas veces.
# Lo NUEVO está marcado con ">>> NUEVO".
# =============================================================================

NOMBRE_APP = "Mi Biblia en Python"      # CONSTANTE: por convención, en MAYÚSCULAS
VERSION_APP = 4

SALMO_23 = [
    "Jehová es mi pastor; nada me faltará.",
    "En lugares de delicados pastos me hará descansar; Junto a aguas de reposo me pastoreará.",
    "Confortará mi alma; Me guiará por sendas de justicia por amor de su nombre.",
    "Aunque ande en valle de sombra de muerte, No temeré mal alguno, "
    "porque tú estarás conmigo; Tu vara y tu cayado me infundirán aliento.",
]


# =============================================================================
# >>> NUEVO: FUNCIONES
# =============================================================================
# Sintaxis:  def nombre(parámetros):  ...  return valor
# - "def" DEFINE la función (no la ejecuta). Se ejecuta al LLAMARLA: nombre().
# - Los PARÁMETROS son variables que reciben los datos de entrada.
# - "return" DEVUELVE un resultado a quien llamó. Sin return, devuelve None.
# - La primera línea entre triples comillas es la DOCSTRING (documentación).

def formatear_referencia(libro, capitulo, versiculo):
    """Devuelve la referencia en texto: 'Juan 3:16'."""
    return f"{libro} {capitulo}:{versiculo}"


def mostrar_encabezado():
    """Imprime el título del programa. No devuelve nada (solo muestra)."""
    print("=" * 60)
    print(f"{NOMBRE_APP}  ·  versión {VERSION_APP}")
    print("=" * 60)


def mostrar_menu(nombre_usuario):
    """Imprime las opciones del menú."""
    print(f"\n--- MENÚ de {nombre_usuario} ---")
    print("1. Leer el Salmo 23")
    print("2. Versículo según el día de la semana")
    print("3. Juego: adivina el número del capítulo")
    print("0. Salir")


def leer_salmo(versiculos, mostrar_numeros=True):
    """Muestra una lista de versículos.

    `mostrar_numeros` es un parámetro con VALOR POR DEFECTO: si no lo pasas,
    vale True. Así la función es flexible sin complicar las llamadas simples.
    """
    print("\nSalmo 23")
    for i in range(len(versiculos)):
        if mostrar_numeros:
            print(f"  {i + 1}. {versiculos[i]}")
        else:
            print(f"  {versiculos[i]}")


def versiculo_del_dia(dia):
    """Devuelve (como texto) el versículo que corresponde al día 1-7."""
    if dia == 7:
        return "«Acuérdate del día de reposo para santificarlo.» (Éxodo 20:8)"
    elif 1 <= dia <= 5:                       # comparación encadenada
        return "«Todo lo puedo en Cristo que me fortalece.» (Filipenses 4:13)"
    elif dia == 6:
        return "«Jehová es mi pastor; nada me faltará.» (Salmos 23:1)"
    return "Ese día no existe. Escribe un número del 1 al 7."


def juego_adivinar(secreto=23, max_intentos=5):
    """Juego de adivinanza. Devuelve True si el jugador acertó, False si no."""
    print("\nAdivina en qué capítulo de Salmos está «Jehová es mi pastor».")
    for intento in range(1, max_intentos + 1):
        respuesta = input(f"Intento {intento}/{max_intentos} (o 'x' para rendirte): ")
        if respuesta == "x":
            break
        if not respuesta.isdigit():
            print("Escribe solo números.")
            continue
        numero = int(respuesta)
        if numero == secreto:
            print(f"¡Correcto! Lo lograste en {intento} intento(s).")
            return True                        # return TERMINA la función
        print("Más alto." if numero < secreto else "Más bajo.")
    print(f"Era el capítulo {secreto}.")
    return False


# >>> NUEVO: una función lambda es una función pequeña de una sola expresión,
# sin nombre propio. Aquí la guardamos en una variable.
es_numero = lambda texto: texto.isdigit()


# =============================================================================
# >>> NUEVO: main() — el "director de orquesta" del programa
# =============================================================================
def main():
    """Punto de entrada: arma el menú y llama a las funciones de arriba."""
    mostrar_encabezado()
    nombre_usuario = input("¿Cómo te llamas? ")
    aciertos = 0

    while True:
        mostrar_menu(nombre_usuario)
        opcion = input("Elige una opción: ")

        if opcion == "1":
            leer_salmo(SALMO_23)
        elif opcion == "2":
            dia = input("Número del día (1=lunes … 7=domingo): ")
            if es_numero(dia):
                print(versiculo_del_dia(int(dia)))     # llamada dentro de otra
            else:
                print("Escribe un número.")
        elif opcion == "3":
            if juego_adivinar():                       # usa el valor devuelto
                aciertos += 1
            print(f"Juegos ganados: {aciertos}")
        elif opcion == "0":
            print(f"Dios te bendiga, {nombre_usuario}. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


# >>> NUEVO: esta condición evita que main() se ejecute si OTRO archivo importa
# este (lo aprovecharemos en la Etapa 08). "__name__" vale "__main__" solo
# cuando ejecutas ESTE archivo directamente.
if __name__ == "__main__":
    main()
