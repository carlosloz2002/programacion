"""
UT02_A06. Adivina el número
El ordenador elige un número del 1 al 100 y el usuario intenta adivinarlo
con un límite de intentos, pistas de mayor/menor y control mediante indicador.
"""

import random

# Constante con el máximo de intentos permitidos
MAX_INTENTOS = 7

# El ordenador elige un número secreto del 1 al 100
secreto = random.randint(1, 100)

# Inicializamos variables y el indicador (bandera) para el bucle
intentos = 0
acertado = False

print("He pensado un número del 1 al 100.")

# El bucle termina al acertar o agotar los intentos, controlado por condición e indicador (sin break)
while not acertado and intentos < MAX_INTENTOS:
    intentos += 1

    # Solicitamos el intento al usuario
    intento_usuario = int(input(f"Intento {intentos}: "))

    # Comprobamos si ha acertado o si el número secreto es mayor/menor
    if intento_usuario == secreto:
        acertado = True
    elif intento_usuario < secreto:
        print("Es mayor.")
    else:
        print("Es menor.")

# Al final, mostramos el resultado según si se ha acertado o se han agotado los intentos
if acertado:
    print(f"¡Acertado en {intentos} intentos!")
else:
    print(f"Has agotado los intentos. El número secreto era: {secreto}")