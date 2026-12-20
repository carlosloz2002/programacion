"""UT03_A01. Funciones de un videojuego."""

PUNTOS_NIVEL = 1000


def mostrar_cabecera(jugador: str) -> None:
    """Muestra «Partida de» y el nombre del jugador entre dos líneas de
    asteriscos de la misma longitud que el texto."""
    texto = f"Partida de {jugador}"
    linea = "*" * len(texto)
    print(linea)
    print(texto)
    print(linea)


def calcular_nivel(experiencia: int) -> int:
    """Devuelve el nivel del jugador: empieza en el 1 y sube uno por cada
    PUNTOS_NIVEL puntos de experiencia."""
    return experiencia // PUNTOS_NIVEL + 1


def obtener_rango(nivel: int) -> str:
    """Devuelve «Novato» (niveles 1-4), «Veterano» (5-9) o «Leyenda» (10+)."""
    if nivel <= 4:
        rango = "Novato"
    elif nivel <= 9:
        rango = "Veterano"
    else:
        rango = "Leyenda"
    return rango


jugador = input("Jugador: ")
experiencia = int(input("Experiencia: "))

mostrar_cabecera(jugador)
nivel = calcular_nivel(experiencia)
print(f"Nivel: {nivel}")
print(f"Rango: {obtener_rango(nivel)}")
