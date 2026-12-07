"""
UT02_A04. Suma de los pares y vocales de un texto
"""

# ==========================================
# Parte A. Suma de los pares de 2 a n
# ==========================================

# Leemos el valor de n
n = int(input("n: "))

# 1. Con bucle while (contador que avanza de 2 en 2)
suma_while = 0
contador = 2
while contador <= n:
    suma_while += contador
    contador += 2

# 2. Con bucle for y range() con paso (inicio, fin + 1, paso)
suma_for = 0
for i in range(2, n + 1, 2):
    suma_for += i

# Mostramos ambos resultados
print("Suma de los pares (while):", suma_while)
print("Suma de los pares (for):", suma_for)


# ==========================================
# Parte B. Conteo de vocales (con y sin tilde)
# ==========================================

# Constante con todas las vocales (minúsculas, mayúsculas y acentuadas)
VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"

# Leemos el texto
texto = input("Texto: ")

# Recorremos el texto con for y usamos in para contar vocales
contador_vocales = 0
for letra in texto:
    if letra in VOCALES:
        contador_vocales += 1

print("Vocales:", contador_vocales)