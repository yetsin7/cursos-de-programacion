# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 08 — Módulos
# ARCHIVO: main.py
# PUNTO DE ENTRADA: solo coordina a los demás módulos.
# =============================================================================
#
# Ejecuta el programa con:   python main.py
#
# Observa lo corto que quedó: ya no contiene datos ni lógica, solo "dirige".
# =============================================================================

import consulta
import interfaz
from errores import BibliaError
from utilidades import formatear_referencia


def ejecutar_opcion(opcion, favoritos):
    """Ejecuta UNA opción del menú. Puede lanzar BibliaError."""
    if opcion == "1":
        libro, capitulo, _ = consulta.parsear_referencia(input("Capítulo a leer (ej: Salmos 23:1): "))
        interfaz.mostrar_capitulo(libro, capitulo, consulta.leer_capitulo(libro, capitulo))

    elif opcion == "2":
        referencia = consulta.parsear_referencia(input("Referencia: "))
        interfaz.mostrar_versiculo(referencia, consulta.buscar_versiculo(*referencia))

    elif opcion == "3":
        referencia = consulta.versiculo_al_azar()
        interfaz.mostrar_versiculo(referencia, consulta.buscar_versiculo(*referencia))

    elif opcion == "4":
        referencia = consulta.versiculo_del_dia()
        print("\n✨ Versículo del día")
        interfaz.mostrar_versiculo(referencia, consulta.buscar_versiculo(*referencia))

    elif opcion == "5":
        palabra = interfaz.pedir_texto("Palabra a buscar (mínimo 3 letras): ", minimo=3)
        interfaz.mostrar_resultados(palabra, consulta.buscar_palabra(palabra))

    elif opcion == "6":
        print("★ " + ", ".join(formatear_referencia(*f) for f in favoritos)
              if favoritos else "Aún no tienes favoritos.")

    elif opcion == "7":
        referencia = consulta.parsear_referencia(input("Referencia a guardar: "))
        consulta.buscar_versiculo(*referencia)              # valida que exista
        if referencia in favoritos:
            print("Ya estaba en tus favoritos.")
        else:
            favoritos.append(referencia)
            print("¡Guardado!")
    else:
        print("Opción no válida. Intenta de nuevo.")


def main():
    interfaz.mostrar_encabezado()
    nombre_usuario = interfaz.pedir_texto("¿Cómo te llamas? ")
    favoritos = []

    while True:
        interfaz.mostrar_menu(nombre_usuario, len(favoritos))
        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            break
        try:
            ejecutar_opcion(opcion, favoritos)
        except BibliaError as error:
            print(f"⚠ {error}")
        except KeyboardInterrupt:
            print("\n(Interrumpido)")
            break

    print(f"Dios te bendiga, {nombre_usuario.title()}. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
