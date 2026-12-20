"""Predicción con variables locales y globales."""

nivel = 1


def subir_nivel(nivel: int) -> int:
    """Devuelve el nivel siguiente."""
    nivel = nivel + 1
    print("Dentro:", nivel)
    return nivel


def mostrar() -> None:
    """Muestra el nivel global."""
    print("Global:", nivel)


subir_nivel(nivel)
mostrar()
nivel = subir_nivel(nivel)
mostrar()

# UT03_A03 Parte B. Salida prevista:
#   Dentro: 2
#   Global: 1
#   Dentro: 2
#   Global: 2
#
# Explicación:
# - El parámetro `nivel` de subir_nivel() es una variable LOCAL que tapa a la
#   global. Cambiarla dentro de la función no cambia la global.
# - Línea 18: se llama con nivel=1, dentro vale 2, pero el valor devuelto no
#   se guarda en ninguna variable, así que se pierde. La global sigue en 1,
#   por eso mostrar() imprime «Global: 1».
# - Línea 20: el valor devuelto (2) se asigna a la global `nivel`, así que
#   ahora sí cambia y mostrar() imprime «Global: 2».
# - mostrar() no tiene ninguna variable `nivel` propia, así que lee la global.
