# =============================================================================
# ARCHIVO: 01_aritmeticos.py
# TEMA: Operadores aritméticos — matemáticas en Python
# =============================================================================
#
# Los operadores aritméticos funcionan igual que en matemáticas,
# con algunas adiciones propias de la programación.
# =============================================================================

a = 10
b = 3

# Suma
print(a + b)        # 13

# Resta
print(a - b)        # 7

# Multiplicación
print(a * b)        # 30

# División (siempre devuelve float)
print(a / b)        # 3.3333...

# División entera (descarta los decimales, solo el cociente)
print(a // b)       # 3   → cuántas veces cabe 3 en 10

# Módulo o residuo (el sobrante de una división)
print(a % b)        # 1   → 10 / 3 = 3 y sobra 1

# Potencia (a elevado a la b)
print(a ** b)       # 1000  → 10³ = 1000


# --- ¿Para qué sirve el módulo (%)? ---
# Es muy útil para saber si un número es par o impar:

numero = 8
if numero % 2 == 0:
    print(f"{numero} es par")
else:
    print(f"{numero} es impar")

# También para saber si un número es divisible por otro:
print(15 % 5)   # 0  → 15 es divisible por 5 (no sobra nada)
print(17 % 5)   # 2  → 17 no es divisible por 5 (sobran 2)


# --- ORDEN DE OPERACIONES ---
# Python respeta el orden matemático: primero ** luego * / // % y luego + -
# Usa paréntesis para cambiar el orden.

resultado1 = 2 + 3 * 4       # 14 (primero multiplica, luego suma)
resultado2 = (2 + 3) * 4     # 20 (los paréntesis van primero)

print(resultado1)   # 14
print(resultado2)   # 20


# --- OPERACIONES CON FLOATS ---
precio = 150.0
descuento = 0.10          # 10% de descuento

ahorro = precio * descuento
precio_final = precio - ahorro

print(f"Precio original: ${precio}")
print(f"Descuento (10%): ${ahorro}")
print(f"Precio final: ${precio_final}")


# --- NOTA SOBRE PRECISIÓN DECIMAL ---
# Los computadores a veces tienen pequeños errores con decimales:
print(0.1 + 0.2)     # 0.30000000000000004  ← error de precisión flotante
# Esto es normal y ocurre en casi todos los lenguajes de programación.
# Para cálculos financieros precisos existe el módulo 'decimal' (lo verás después).
