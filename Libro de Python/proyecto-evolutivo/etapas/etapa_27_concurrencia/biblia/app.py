# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 27 — Concurrencia
# ARCHIVO: biblia/app.py
# PUNTO DE ENTRADA.
# =============================================================================

from biblia import consulta
from biblia import analisis, asistente, automatizacion, importador, paralelo, similares
from biblia.utilidades import cronometrar, medir
from biblia import interfaz
from biblia.errores import BibliaError
from biblia.utilidades import resumir
from biblia import almacenamiento
from biblia import estadisticas
from biblia.plan import PlanDeLectura, PlanYaTerminado
from biblia.marcadores import Favorito, Nota


def ejecutar_opcion(opcion, marcadores, plan):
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
        # >>> NUEVO: la búsqueda se mide con el decorador @cronometrar
        buscar = cronometrar(consulta.biblia.buscar)
        interfaz.mostrar_resultados(palabra, buscar(palabra))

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

    elif opcion == "10":
        for linea in estadisticas.resumen(consulta.biblia):
            print(linea)

    elif opcion == "13":
        referencia = input("Capítulo (ej: Salmos 23:1) o un libro entero (ej: Judas): ").strip()
        try:
            libro, capitulo, _ = consulta.parsear_referencia(referencia)
            print("Creado:", automatizacion.exportar_capitulo(consulta.biblia, libro, capitulo))
        except BibliaError:
            libro = consulta.encontrar_libro(referencia)       # si no es referencia, es un libro
            rutas = automatizacion.exportar_libro(consulta.biblia, libro)
            print(f"Creados {len(rutas)} archivos en {rutas[0].parent}")

    elif opcion == "18":
        palabra = interfaz.pedir_texto("Palabra a contar en toda la Biblia: ", minimo=3)
        print("Contando con 3 estrategias...")
        for nombre, segundos, total in paralelo.comparar(palabra):
            print(f"  {nombre.ljust(11)} {segundos:6.2f} s   →  «{palabra}» aparece {total} veces")
        segundos, secuencial = paralelo.demo_asyncio()
        print(f"\nasyncio: 50 descargas simuladas de 0.1 s tardaron {segundos:.1f} s (una por una: {secuencial:.0f} s)")

    elif opcion == "17":
        pregunta = interfaz.pedir_texto("¿Qué quieres estudiar? (ej: ¿Qué dice la Biblia sobre el miedo?): ")
        ayudante = asistente.Asistente(_buscador_semantico())
        try:
            respuesta, contexto = ayudante.preguntar(pregunta)
        except asistente.ModeloNoDisponible as error:
            print(f"⚠ {error}")
        else:
            print(f"\n{respuesta}\n\nVersículos consultados: " + ", ".join(v.referencia for v in contexto))

    elif opcion == "16":
        print("Entrenando el modelo con toda la Biblia (la primera vez tarda unos segundos)...")
        buscador = _buscador_semantico()
        frase = interfaz.pedir_texto("Escribe una idea o un versículo (ej: Juan 3:16 / 'Dios me cuida'): ")
        try:
            base = consulta.pedir_versiculo(frase)
            resultados = buscador.parecidos_a(base)
            print(f"\nParecidos a {base.referencia}:")
        except BibliaError:
            resultados = buscador.buscar_por_significado(frase)
            print(f"\nVersículos relacionados con «{frase}»:")
        for v, puntaje in resultados:
            print(f"  {puntaje:.2f}  {v.referencia.ljust(14)} {resumir(v.texto, 60)}")

    elif opcion == "15":
        df = analisis.a_dataframe(consulta.biblia)
        print(f"\nTabla de datos: {df.shape[0]} filas × {df.shape[1]} columnas\n")
        print(analisis.comparar_testamentos(df).to_string())
        print("\nPalabras más usadas en el Nuevo Testamento:")
        print(analisis.palabras_frecuentes(df, "Nuevo", top=8).to_string())
        print("\nGráfico guardado en:", analisis.graficar_libros(analisis.resumen_por_libro(df)))

    elif opcion == "14":
        print("Respaldo creado:", automatizacion.respaldar_datos())

    elif opcion == "12":
        d = importador.devocional_de_ejemplo()
        print(f"\n🌅 {d.titulo}  ({d.fecha})")
        interfaz.mostrar_versiculo(consulta.pedir_versiculo(d.referencia))   # lo cruzamos con NUESTRA Biblia
        for reflexion in d.reflexiones:
            print(f"  · {reflexion}")
        print("  Etiquetas:", ", ".join(d.etiquetas))

    elif opcion == "11":
        menu_plan(plan)

    elif opcion == "9":
        ruta = almacenamiento.exportar_csv(marcadores)
        print(f"Exportado a: {ruta}")
    else:
        print("Opción no válida. Intenta de nuevo.")


def menu_plan(plan):
    """Submenú del plan de lectura: ver avance, leer el siguiente capítulo."""
    print(f"\n📖 {plan.nombre}")
    print(plan.barra(), f"({len(plan.leidos)} de {len(plan.capitulos)} capítulos)")
    try:
        libro, capitulo = plan.siguiente()
    except PlanYaTerminado as fin:
        print(fin)
        return
    print(f"Siguiente: {libro} {capitulo}")
    if input("¿Leerlo ahora y marcarlo como leído? (s/n): ").strip().lower() == "s":
        interfaz.mostrar_capitulo(consulta.biblia.capitulo(libro, capitulo))
        plan.marcar_leido(libro, capitulo)
        plan.guardar()
        print("✔ Marcado como leído.")


_cache_buscador = None


def _buscador_semantico():
    """Entrena el modelo UNA sola vez y lo reutiliza (patrón "perezoso": solo si se necesita)."""
    global _cache_buscador
    if _cache_buscador is None:
        _cache_buscador = similares.BuscadorSemantico(list(consulta.biblia))
    return _cache_buscador


def main():
    interfaz.mostrar_encabezado()
    nombre_usuario = interfaz.pedir_texto("¿Cómo te llamas? ")
    # >>> NUEVO: al iniciar, recuperamos lo que se guardó la vez anterior.
    with medir("cargar marcadores"):            # >>> NUEVO: administrador de contexto propio
        marcadores = almacenamiento.cargar_marcadores(consulta.biblia)
    plan = PlanDeLectura.desde_biblia("Mini plan de lectura", consulta.biblia)
    plan.cargar()
    if len(marcadores):
        print(f"Recuperé {len(marcadores)} marcador(es) de tu sesión anterior.")

    while True:
        interfaz.mostrar_menu(nombre_usuario, len(marcadores))
        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            break
        try:
            ejecutar_opcion(opcion, marcadores, plan)
            if opcion in ("7", "8"):                       # solo guardamos si hubo cambios
                almacenamiento.guardar_marcadores(marcadores)
        except BibliaError as error:
            print(f"⚠ {error}")
        except KeyboardInterrupt:
            print("\n(Interrumpido)")
            break

    print(f"Dios te bendiga, {nombre_usuario.title()}. ¡Hasta pronto!")


if __name__ == "__main__":
    main()
