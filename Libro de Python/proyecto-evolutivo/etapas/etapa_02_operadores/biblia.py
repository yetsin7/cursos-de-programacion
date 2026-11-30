# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 02 — Operadores
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Partimos de la Etapa 01. Lo NUEVO está marcado con ">>> NUEVO".
# Ahora el programa hace CÁLCULOS y COMPARACIONES con operadores.
# =============================================================================

# --- Datos (igual que en la Etapa 01) ---------------------------------------
nombre_app = "Mi Biblia en Python"
version_app = 2
traduccion = "Reina-Valera 1960"

libro = "Juan"
capitulo = 3
versiculo = 16
texto = (
    "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito, "
    "para que todo aquel que en él cree, no se pierda, mas tenga vida eterna."
)

print("=" * 60)
print(f"{nombre_app}  ·  versión {version_app}")
print(f"Traducción: {traduccion}")
print("=" * 60)

nombre_usuario = input("¿Cómo te llamas? ")
print(f"\nBienvenido, {nombre_usuario}. Este es el versículo de hoy:\n")
print(f"{libro} {capitulo}:{versiculo}")
print(f'"{texto}"')


# =============================================================================
# >>> NUEVO: 1. OPERADORES ARITMÉTICOS  (+  -  *  /  //  %  **)
# =============================================================================
# Datos reales: el capítulo 3 de Juan tiene 36 versículos.
versiculos_del_capitulo = 36

# Pedimos un número. input() devuelve texto, así que lo convertimos con int().
leidos = int(input("\n¿Cuántos versículos de Juan 3 has leído? "))

restantes = versiculos_del_capitulo - leidos            # resta
porcentaje = leidos / versiculos_del_capitulo * 100     # "/" siempre da decimal
print(f"Te faltan {restantes} versículos.")
print(f"Progreso: {porcentaje:.1f}%")                   # :.1f → 1 decimal

# División entera (//) y resto (%): ¿cuántas "tandas" de 10 versículos?
tandas_completas = leidos // 10       # 25 // 10 = 2  (cociente sin decimales)
sobrantes = leidos % 10               # 25 % 10 = 5   (lo que sobra)
print(f"Eso son {tandas_completas} tandas de 10 y te sobran {sobrantes}.")

# Operador de asignación compuesto: "+=" es lo mismo que  leidos = leidos + 1
leidos += 1
print(f"Si lees el versículo de hoy, llevarás {leidos}.")


# =============================================================================
# >>> NUEVO: 2. OPERADORES DE COMPARACIÓN  (==  !=  >  <  >=  <=)
# =============================================================================
# Cada comparación produce un bool: True (verdadero) o False (falso).
termino_el_capitulo = leidos >= versiculos_del_capitulo
print(f"\n¿Terminaste el capítulo? {termino_el_capitulo}")

es_juan_3_16 = (libro == "Juan") and (capitulo == 3) and (versiculo == 16)
print(f"¿Es el versículo más famoso? {es_juan_3_16}")


# =============================================================================
# >>> NUEVO: 3. OPERADORES LÓGICOS  (and  or  not)  y de pertenencia (in)
# =============================================================================
evangelios = ["Mateo", "Marcos", "Lucas", "Juan"]

es_evangelio = libro in evangelios              # ¿está "libro" dentro de la lista?
print(f"¿{libro} es un evangelio? {es_evangelio}")

# "and": ambas condiciones deben cumplirse. "or": basta con una. "not": invierte.
puede_celebrar = es_evangelio and not termino_el_capitulo
print(f"¿Sigue la lectura del evangelio? {puede_celebrar}")


# ¿Qué viene en la próxima etapa?
# Las comparaciones dan True/False, pero aún no las usamos para DECIDIR.
# En la Etapa 03 las llevaremos a if/elif/else y a bucles: nace el menú.
