"""Mayor de tres números y paridad"""

# Lectura de los tres números enteros
num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))
num3 = int(input("Ingrese otro numero: "))

# Parte A: Encontrar el mayor de los tres sin usar max()
if num1 > num2 and num1 > num3:
    mayor = num1
elif num2 > num1 and num2 > num3:
    mayor = num2
else:
    mayor = num3

print("El mayor es", mayor)

# Parte B: Indicar si es par o impar, y si es múltiplo de 5
if mayor % 2 == 0:
    print("El mayor es par", mayor)
else:
    print("El mayor es impar", mayor)
if mayor % 5 == 0:
    print("Es múltiplo de 5", mayor)
