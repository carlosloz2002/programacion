"""
UT02_A05. Suma de números hasta un 0
Lee números enteros hasta que se escriba un 0, con lectura anticipada,
y muestra cuántos se han leído (sin el 0), su suma y cuántos son positivos.
"""

# Inicializamos contadores y acumuladores
cantidad_numeros = 0
suma = 0
positivos = 0

# Lectura anticipada antes de entrar al bucle
numero = int(input("Número (0 para terminar): "))

# Bucle while con centinela (el centinela es el 0)
while numero != 0:
    cantidad_numeros += 1
    suma += numero

    if numero > 0:
        positivos += 1

    # Lectura de nuevo dentro del bucle para actualizar el centinela
    numero = int(input("Número (0 para terminar): "))

# Mostramos los resultados finales
print("Números leídos:", cantidad_numeros)
print("Suma:", suma)
print("Positivos:", positivos)

# ==========================================
# Explicación del caso en que el primer número es un 0:
# ==========================================
# Si el usuario introduce un 0 en la primera lectura anticipada, la condición
# del bucle (numero != 0) se evalúa como falsa inmediatamente. Por lo tanto,
# el bucle no llega a ejecutarse ni una sola vez. El programa pasa directo a
# mostrar los resultados con los valores iniciales: 0 números leídos, suma 0
# y 0 positivos, evitando errores y procesando correctamente el escenario de salida directa.