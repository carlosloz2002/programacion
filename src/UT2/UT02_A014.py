"""UT02_A14. Orden de los mensajes con try, except, else y finally."""

# =====================================================================
# PROGRAMA 1 (prediccion1.py)
# =====================================================================
for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")

# PREDICCIÓN (sin ejecutar):
#   range(2, -1, -1) recorre 2, 1, 0 (el -1 no se incluye).
#   Con 2 y 1 no hay error: se ejecutan try, else y finally.
#   Con 0 salta ZeroDivisionError: se ejecutan except y finally, pero no else.
#     Dividiendo entre 2
#     Resultado: 5
#     Fin del intento
#     Dividiendo entre 1
#     Resultado: 10
#     Fin del intento
#     Dividiendo entre 0
#     No se puede dividir entre 0
#     Fin del intento
#
# SALIDA REAL: idéntica a la predicción.
# DIFERENCIAS: ninguna. "Dividiendo entre 0" sí aparece porque el print va
#   antes de la división: el try ejecuta sus líneas hasta la que falla.
#   El resultado es 5 y no 5.0 porque // es división entera entre enteros.


# =====================================================================
# PROGRAMA 2 (prediccion2.py)
# =====================================================================
for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")

# PREDICCIÓN (sin ejecutar):
#   "4" -> int correcto, 1 / 4 = 0.25 (con / el resultado es float).
#   "x" -> int("x") lanza ValueError -> primer except.
#   "0" -> int correcto, pero 1 / 0 lanza ZeroDivisionError -> segundo except.
#   "Fin" está fuera del bucle: se muestra una sola vez, al final.
#     Inverso de 4 = 0.25
#     x no es una cifra
#     El 0 no tiene inverso
#     Fin
#
# SALIDA REAL: idéntica a la predicción.
# DIFERENCIAS: ninguna. Con "0" no se muestra nada de "Inverso de 0 = ..."
#   porque print evalúa todos sus argumentos antes de mostrar nada, y la
#   excepción salta al calcular 1 / numero.


# =====================================================================
# PROGRAMA 3 (prediccion3.py)
# =====================================================================
texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")

# PREDICCIÓN (sin ejecutar):
#   texto + 5 suma un str y un int: eso lanza TypeError, no ValueError.
#   El except ValueError no la captura, así que no se muestra "Valor no válido".
#   El finally se ejecuta siempre, también cuando la excepción no se captura.
#   Después la excepción sigue sin capturar y el programa termina con error,
#   así que "Total:" y "Fin del programa" no se muestran.
#     Inicio
#     Bloque finally
#     Traceback (most recent call last):
#       ...
#     TypeError: can only concatenate str (not "int") to str
#
# SALIDA REAL:
#     Inicio
#     Bloque finally
#     Traceback (most recent call last):
#       File "prediccion3.py", line 6, in <module>
#         total = texto + 5
#                 ~~~~~~^~~
#     TypeError: can only concatenate str (not "int") to str
#
# DIFERENCIAS: ninguna en el orden de los mensajes. La única diferencia es el
#   detalle del traceback (fichero, línea 6 y la marca ~~~^~~ bajo la
#   operación), que no se puede predecir exactamente y que depende de la
#   versión de Python.
#
# NOTA: en este archivo el programa 3 va el último porque, al no capturar el
#   TypeError, detiene la ejecución. Si fuera antes, los demás no llegarían
#   a ejecutarse.