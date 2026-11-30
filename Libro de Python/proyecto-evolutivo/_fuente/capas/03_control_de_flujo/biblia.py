# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 03 — Control de flujo
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Hasta ahora el programa corría de arriba hacia abajo UNA vez y terminaba.
# Con if/elif/else (decidir) y while/for (repetir) nace el MENÚ interactivo.
# Lo NUEVO está marcado con ">>> NUEVO".
# =============================================================================

nombre_app = "Mi Biblia en Python"
version_app = 3

# Versículos del Salmo 23 (RV60), uno por elemento de la lista.
salmo_23 = [
    "Jehová es mi pastor; nada me faltará.",
    "En lugares de delicados pastos me hará descansar; Junto a aguas de reposo me pastoreará.",
    "Confortará mi alma; Me guiará por sendas de justicia por amor de su nombre.",
    "Aunque ande en valle de sombra de muerte, No temeré mal alguno, "
    "porque tú estarás conmigo; Tu vara y tu cayado me infundirán aliento.",
]

print("=" * 60)
print(f"{nombre_app}  ·  versión {version_app}")
print("=" * 60)
nombre_usuario = input("¿Cómo te llamas? ")


# =============================================================================
# >>> NUEVO: EL MENÚ — un bucle while que se repite hasta que el usuario salga
# =============================================================================
# "while True" significa "repite para siempre"; saldremos con "break".
while True:
    print(f"\n--- MENÚ de {nombre_usuario} ---")
    print("1. Leer el Salmo 23")
    print("2. Versículo según el día de la semana")
    print("3. Juego: adivina el número del capítulo")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    # ---- if / elif / else: elige UN camino según la opción -----------------
    if opcion == "1":
        # >>> NUEVO: bucle for — recorre la lista elemento por elemento.
        # range(len(salmo_23)) genera 0, 1, 2, 3 (los índices de la lista).
        print("\nSalmo 23")
        for i in range(len(salmo_23)):
            numero_de_versiculo = i + 1          # los índices empiezan en 0
            print(f"  {numero_de_versiculo}. {salmo_23[i]}")

    elif opcion == "2":
        dia = input("Número del día (1=lunes … 7=domingo): ")
        if dia == "7":
            print("«Acuérdate del día de reposo para santificarlo.» (Éxodo 20:8)")
        elif dia == "1" or dia == "2" or dia == "3" or dia == "4" or dia == "5":
            print("«Todo lo puedo en Cristo que me fortalece.» (Filipenses 4:13)")
        elif dia == "6":
            print("«Jehová es mi pastor; nada me faltará.» (Salmos 23:1)")
        else:
            # "else" atrapa todo lo que no cumplió las condiciones anteriores
            print("Ese día no existe. Escribe un número del 1 al 7.")

    elif opcion == "3":
        secreto = 23            # Pista: es el capítulo del "Jehová es mi pastor"
        intentos = 0
        print("\nAdivina en qué capítulo de Salmos está «Jehová es mi pastor».")
        while True:
            respuesta = input("Tu respuesta (o 'x' para rendirte): ")
            if respuesta == "x":
                print(f"Era el capítulo {secreto}.")
                break                      # >>> NUEVO: break → sale del bucle YA
            if not respuesta.isdigit():
                print("Escribe solo números.")
                continue                   # >>> NUEVO: continue → salta a la siguiente vuelta
            intentos += 1
            if int(respuesta) == secreto:
                print(f"¡Correcto! Lo lograste en {intentos} intento(s).")
                break
            elif int(respuesta) < secreto:
                print("Más alto.")
            else:
                print("Más bajo.")

    elif opcion == "0":
        print(f"Dios te bendiga, {nombre_usuario}. ¡Hasta pronto!")
        break                              # sale del menú principal

    else:
        print("Opción no válida. Intenta de nuevo.")


# ¿Qué viene en la próxima etapa?
# Este archivo ya es largo y repite cosas. En la Etapa 04 lo ordenaremos con
# FUNCIONES: cada opción del menú se convertirá en un bloque con nombre.
