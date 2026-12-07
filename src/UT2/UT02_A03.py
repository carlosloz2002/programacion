"""Calculadora de cuatro operaciones"""
from unittest import case

# Lectura del primer número
num1_srt = int(input("Primer numero: "))
num1_srt = num1_srt.replace("," , ".")
num1 = float(num1_srt)

# Lectura de la operación
operacion = input("Operacion (+ - * /): ")

# Lectura del segundo número
num2_str = input("Segundo numero: ")
num2_str = num2_str.replace("," , ".")
num2 = float(num2_str)

# Selección de la operación con match
match operacion:
    case "+":
        resultado = num1 + num2
        # Formatear el resultado con coma decimal y 2 decimales
        res_texto = "%2.f" % resultado
        res_texto = res_texto.replace("," , ".")
        print("Resultado: ", res_texto)

    case "-":
        resultado = num1 - num2
        res_texto = "%2.f" % resultado
        res_texto = res_texto.replace("," , ".")
        print("Resultado: ", res_texto)

    case "*":
        resultado = num1 * num2
        res_texto = "%2.f" % resultado
        res_texto = res_texto.replace("," , ".")
        print("Resultado: ", res_texto)

    case "/":
        if num2 == 0:
            print("No se puede dividir por 0")
        else:
            resultado = num1 / num2
            res_texto = "%2.f" % resultado
            res_texto = res_texto.replace("," , ".")
            print("Resultado: ", res_texto)

    case _:
        print("Operacion no valida", operacion)

