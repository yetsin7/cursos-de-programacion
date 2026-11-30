# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 09 — Programación Orientada a Objetos
# ARCHIVO: main.py
# PUNTO DE ENTRADA.
# =============================================================================

import consulta
import interfaz
from errores import BibliaError
from marcadores import ColeccionMarcadores, Favorito, Nota


def ejecutar_opcion(opcion, marcadores):
    if opcion == "1":
        libro, capitulo, _ = consulta.parsear_referencia(input("Capítulo a leer (ej: Salmos 23:1): "))
        interfaz.mostrar_capitulo(consulta.biblia.capitulo(libro, capitulo))

    elif opcion == "2":
        interfaz.mostrar_versiculo(consulta.pedir_versiculo(input("Referencia: ")))

    elif opcion == "3":
        interfaz.mostrar_versiculo(consulta.versiculo_al_azar())

    elif opcion == "4":
        print("\n✨ Versículo del día")
        interfaz.mostrar_versiculo(consulta.versiculo_del_dia())

    elif opcion == "5":
        palabra = interfaz.pedir_texto("Palabra a buscar (mínimo 3 letras): ", minimo=3)
        interfaz.mostrar_resultados(palabra, consulta.biblia.buscar(palabra))

    elif opcion == "6":
        if not len(marcadores):
            print("Aún no tienes marcadores.")
        for marcador in marcadores:
            # POLIMORFISMO: no preguntamos si es Favorito o Nota; solo llamamos descripcion().
            print(" ", marcador.descripcion())

    elif opcion == "7":
        versiculo = consulta.pedir_versiculo(input("Referencia a guardar: "))
        print("¡Guardado!" if marcadores.agregar(Favorito(versiculo)) else "Ya lo tenías.")

    elif opcion == "8":
        versiculo = consulta.pedir_versiculo(input("Referencia: "))
        texto_nota = interfaz.pedir_texto("Tu nota: ")
        marcadores.agregar(Nota(versiculo, texto_nota))
        print("Nota guardada.")
    else:
        print("Opción no válida. Intenta de nuevo.")


def main():
    interfaz.mostrar_encabezado()
    nombre_usuario = interfaz.pedir_texto("¿Cómo te llamas? ")
    marcadores = ColeccionMarcadores()

    while True:
        interfaz.mostrar_menu(nombre_usuario, len(marcadores))
        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            break
        try:
            ejecutar_opcion(opcion, marcadores)
        except BibliaError as error:
            print(f"⚠ {error}")
        except KeyboardInterrupt:
            print("\n(Interrumpido)")
            break

    print(f"Dios te bendiga, {nombre_usuario.title()}. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
