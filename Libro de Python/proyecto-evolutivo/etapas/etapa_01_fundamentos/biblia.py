# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 01 — Fundamentos
# Programa: "Mi Biblia en Python"
# =============================================================================
#
# Este es el PRIMER paso de un programa que irá creciendo capítulo a capítulo.
# Hoy solo usamos lo más básico: variables, tipos de datos, print() e input().
#
# Para ejecutarlo (desde esta carpeta):
#     python biblia.py
# =============================================================================


# --- 1. VARIABLES -----------------------------------------------------------
# Una variable es un NOMBRE que guarda un valor en la memoria.
# Se crea con el signo "=" (asignación): nombre = valor
# No hace falta declarar el tipo: Python lo deduce solo.

nombre_app = "Mi Biblia en Python"      # str  → texto (entre comillas)
version_app = 1                          # int  → número entero
traduccion = "Reina-Valera 1960"         # str

# Un versículo de ejemplo guardado en variables (un dato por variable):
libro = "Juan"
capitulo = 3                             # int
versiculo = 16                           # int
texto = (
    "Porque de tal manera amó Dios al mundo, que ha dado a su Hijo unigénito, "
    "para que todo aquel que en él cree, no se pierda, mas tenga vida eterna."
)
# Los paréntesis permiten partir un texto largo en varias líneas sin cambiarlo.


# --- 2. PRINT: mostrar información en pantalla ------------------------------
print("=" * 60)                          # "=" * 60 repite el signo 60 veces
print(f"{nombre_app}  ·  versión {version_app}")
print(f"Traducción: {traduccion}")
print("=" * 60)

# --- 3. INPUT: pedir datos al usuario ---------------------------------------
# input() muestra un mensaje, espera a que la persona escriba y ENTER,
# y devuelve lo escrito SIEMPRE como texto (str), aunque sean números.
nombre_usuario = input("¿Cómo te llamas? ")

# --- 4. f-strings: mezclar variables dentro de un texto ---------------------
# Anteponer una f al texto permite poner variables entre llaves { }.
print(f"\nBienvenido, {nombre_usuario}. Este es el versículo de hoy:\n")
print(f"{libro} {capitulo}:{versiculo}")
print(f'"{texto}"')

# --- 5. type(): ¿qué tipo de dato es cada variable? -------------------------
print("\n(Curiosidad de programador)")
print("libro      →", type(libro))        # <class 'str'>
print("capitulo   →", type(capitulo))     # <class 'int'>

# ¿Qué viene en la próxima etapa?
# Hoy el versículo está "fijo". En la Etapa 02 usaremos operadores para
# calcular cosas (por ejemplo, cuántos versículos has leído).
