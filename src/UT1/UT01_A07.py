"""Presupuesto de una parcela"""

# Código nuevo (con cálculo de total a 3774.0 euros)
# Declaración de variables
largo = 32.5
ancho = 18
precio_vallado = 12.75
coste_por_metro_cuadrado = 4.25

perimetro = largo * 2 + ancho * 2
area = largo * ancho

coste_vallado = perimetro * precio_vallado
coste_cesped = area * coste_por_metro_cuadrado
total = coste_vallado + coste_cesped

print("Parcela de", largo, "x", ancho, "metros")
print("Vallado:", coste_vallado, "euros")
print("Césped:", coste_cesped, "euros")
print("Total:", total, "euros")


# Código Antiguo
print("Parcela de", largo, "x", ancho, "metros")
print("Vallado:", coste_vallado,  "euros")
print("Césped:", total, "euros")