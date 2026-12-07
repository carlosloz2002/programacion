"""Muestra la temperatura mínima (corregido)."""

dias = int(input("Número de días: "))

minima = 0
dia = 1
while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if dia == 1 or temperatura < minima:
        minima = temperatura
    dia += 1
print("Temperatura mínima:", minima)

# UT02_A18. Localización de un error con el depurador
#
# TRAZA DEL PROGRAMA ORIGINAL (punto de ruptura en la línea 9, entradas 3, 12, 9, 15)
# Los valores son los que muestra el depurador al detenerse en la línea 9,
# antes de evaluar el if; la última columna es "minima" al terminar la vuelta.
#
# Vuelta | dia | temperatura | minima (en línea 9) | ¿temperatura < minima? | minima al final
# -------+-----+-------------+---------------------+------------------------+----------------
#   1    |  1  |    12.0     |          0          | 12 < 0 -> False        |       0
#   2    |  2  |     9.0     |          0          |  9 < 0 -> False        |       0
#   3    |  3  |    15.0     |          0          | 15 < 0 -> False        |       0
# Tras la vuelta 3, dia = 4 y 4 <= 3 es False: sale del bucle y muestra 0.
#
# CAUSA DEL ERROR
#   "minima" empieza valiendo 0, un valor que no es ninguna de las temperaturas
#   introducidas. Si todas las temperaturas son mayores que 0, la condición
#   temperatura < minima nunca se cumple, "minima" no se actualiza y el
#   programa muestra ese 0 inicial en lugar de la mínima real.
#
# CORRECCIÓN (sin cambiar la estructura: solo cambia la condición de la línea 9)
#   if dia == 1 or temperatura < minima:
#   En la primera vuelta "minima" toma siempre la primera temperatura. A partir
#   de ahí solo se sustituye por otra menor.
#
# TRAZA DEL PROGRAMA CORREGIDO (mismas entradas)
# Vuelta | dia | temperatura | minima (en línea 9) | condición del if               | minima al final
# -------+-----+-------------+---------------------+--------------------------------+----------------
#   1    |  1  |    12.0     |          0          | dia == 1 -> True               |      12.0
#   2    |  2  |     9.0     |        12.0         | 9 < 12 -> True                 |       9.0
#   3    |  3  |    15.0     |         9.0         | False or 15 < 9 -> False       |       9.0
#
# CASOS DE PRUEBA
# Caso | Entradas          | Salida esperada               | Original                      | Corregido
# -----+-------------------+-------------------------------+-------------------------------+--------------------------------
#  1   | 3 / -2, 5, -7     | Temperatura mínima: -7.0      | Temperatura mínima: -7.0 (Sí) | Temperatura mínima: -7.0 (Sí)
#  2   | 3 / 12, 9, 15     | Temperatura mínima: 9.0       | Temperatura mínima: 0 (No)    | Temperatura mínima: 9.0 (Sí)
#   El caso 1 funcionaba en el original porque hay temperaturas menores que 0.
#   El caso 2 muestra el error porque todas las temperaturas son positivas.