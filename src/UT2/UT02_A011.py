import random

# Contadores de victorias de la serie (gana el primero en llegar a 3)
puntos_jugador = 0
puntos_ordenador = 0

# Bucle principal controlado por la condicion de victorias
while puntos_jugador < 3 and puntos_ordenador < 3:
    # Pedir la jugada del usuario y repetir si no es 1, 2 o 3
    jugada_usuario = int(input("1. Piedra  2. Papel  3. Tijera: "))
    while jugada_usuario != 1 and jugada_usuario != 2 and jugada_usuario != 3:
        jugada_usuario = int(input("Elige 1, 2 o 3: "))

    # Generar jugada aleatoria del ordenador y obtener su nombre con match
    jugada_ordenador = random.randint(1, 3)

    match jugada_ordenador:
        case 1:
            nombre_ordenador = "piedra"
        case 2:
            nombre_ordenador = "papel"
        case 3:
            nombre_ordenador = "tijera"

    print("El ordenador saca " + nombre_ordenador + ".")

    # Determinar el resultado de la partida
    if jugada_usuario == jugada_ordenador:
        print("Empate: se repite la partida.")
    elif (
        (jugada_usuario == 1 and jugada_ordenador == 3)
        or (jugada_usuario == 2 and jugada_ordenador == 1)
        or (jugada_usuario == 3 and jugada_ordenador == 2)
    ):
        puntos_jugador = puntos_jugador + 1
        print("Ganas esta partida.")
    else:
        puntos_ordenador = puntos_ordenador + 1
        print("Gana el ordenador.")

    # Mostrar marcador actualizado tras cada partida
    print(
        "Marcador (tú - ordenador): "
        + str(puntos_jugador)
        + " - "
        + str(puntos_ordenador)
    )

# Mensaje final al terminar la serie
if puntos_jugador == 3:
    print("¡Has ganado la serie!")
else:
    print("Ha ganado el ordenador la serie.")