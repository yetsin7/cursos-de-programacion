# =============================================================================
# ARCHIVO: 01_hola_mundo.py
# TEMA: Tu primer programa en Python
# =============================================================================
#
# print() es la función más básica de Python.
# Sirve para mostrar texto o valores en la consola (la ventana negra).
# Todo lo que pongas dentro de los paréntesis, Python lo imprimirá.
#
# Las comillas ("" o '') indican que lo que está adentro es TEXTO.
# En programación, el texto se llama "string" (cadena de caracteres).
# =============================================================================


# Esto imprime el texto clásico de todo primer programa
print("Hola, mundo!")

# También puedes imprimir en español sin problema
print("¡Bienvenido al Libro de Python!")

# Puedes imprimir números directamente, sin comillas
print(42)
print(3.14)

# Puedes imprimir varias cosas separadas por comas en un solo print()
# Python automáticamente pone un espacio entre ellas
print("Mi número favorito es", 7)

# Para imprimir una línea vacía (un espacio en blanco), usa print() solo
print()
print("Línea después del espacio")

# Puedes combinar texto y números usando el operador + con str()
# (str() convierte un número a texto para poder unirlos)
edad = 25
print("Tengo " + str(edad) + " años")

# O de forma más moderna, usando f-strings (lo verás más adelante en detalle)
nombre = "Python"
print(f"Estoy aprendiendo {nombre}")


# =============================================================================
# EJECUTA ESTE ARCHIVO y observa cada línea que aparece en la consola.
# Luego prueba cambiar los textos y números para ver qué pasa.
# =============================================================================
