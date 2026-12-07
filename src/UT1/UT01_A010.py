# UT01_A10.py
#
# PARTE A: Evaluación de expresiones
#
# a) 5 + 3 * 2 ** 2 -> 5 + 3 * 4 -> 5 + 12 = 17
# b) (5 + 3) * 2 ** 2 -> 8 * 2 ** 2 -> 8 * 4 = 32
# c) 17 // 5 * 5 + 17 % 5 -> 3 * 5 + 2 -> 15 + 2 = 17
# d) -9 // 4 es -3 y -9 % 4 es 3
# e) not 3 > 2 or 1 == 1.0 -> not True or True -> False or True = True
# f) 4 > 2 > 1 -> (4 > 2) y (2 > 1) -> True and True = True
# g) "casa" < "Casa" -> 'c' (99) < 'C' (67) = False
# h) 3 > 2 and "a" in "hola" or 1 / 0 > 0 -> True and True or (no se evalúa) = True
# i) 2 ** -1 -> 0.5

# Comprobaciones de la Parte A en consola:
print("a)", 5 + 3 * 2 ** 2)
print("b)", (5 + 3) * 2 ** 2)
print("c)", 17 // 5 * 5 + 17 % 5)
print("d)", -9 // 4, "y", -9 % 4)
print("e)", not 3 > 2 or 1 == 1.0)
print("f)", 4 > 2 > 1)
print("g)", "casa" < "Casa")
print("h)", 3 > 2 and "a" in "hola" or 1 / 0 > 0)
print("i)", 2 ** -1)

print("-" * 30)

# PARTE B y C: Expresión para año bisiesto sin estructuras de control

# Comprobaciones
anios_test = [2024, 2000, 1900, 2026]

for anio in anios_test:
    es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)
    print(f"¿El año {anio} es bisiesto?: {es_bisiesto}")
