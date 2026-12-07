# UT02_A17. Casos de prueba del menú de conversión (programa de UT02_A09)
#
# CLASES DE EQUIVALENCIA
#   opcion:
#     - Válidas, conversión ........ "1", "2", "3", "4"
#     - Válida, salida ............. "0"
#     - No válidas ................. número fuera del menú ("5"), letra ("a"),
#                                    línea vacía ("")
#     - Límites probados ........... 0 (inferior), 4 (superior), 5 (fuera)
#   valor a convertir:
#     - Positivo (10, 100, 212) / negativo (-40, -5) / cero (0)
#     - Decimal con coma ("2,5") / decimal con punto ("2.5")
#     - Texto no numérico ("abc") / línea vacía ("")
#   Valores conocidos: -40 °C = -40 °F ; 100 °C = 212 °F ; 0 °C = 32 °F
#
# TABLA DE CASOS (la salida esperada se escribió ANTES de ejecutar)
# Caso | Entradas       | Salida esperada                | Salida obtenida                | Correcto
# -----+----------------+--------------------------------+--------------------------------+---------
#  1   | 1 / 10         | 10,00 km = 6,21 millas         | 10,00 km = 6,21 millas         | Sí
#  2   | 2 / 1          | 1,00 millas = 1,61 km          | 1,00 millas = 1,61 km          | Sí
#  3   | 3 / 100        | 100,00 °C = 212,00 °F          | 100,00 °C = 212,00 °F          | Sí
#  4   | 3 / -40        | -40,00 °C = -40,00 °F          | -40,00 °C = -40,00 °F          | Sí
#  5   | 4 / 212        | 212,00 °F = 100,00 °C          | 212,00 °F = 100,00 °C          | Sí
#  6   | 4 / -40        | -40,00 °F = -40,00 °C          | -40,00 °F = -40,00 °C          | Sí
#  7   | 3 / 0          | 0,00 °C = 32,00 °F             | 0,00 °C = 32,00 °F             | Sí
#  8   | 1 / 2,5        | 2,50 km = 1,55 millas          | 2,50 km = 1,55 millas          | Sí
#  9   | 2 / 2.5        | 2,50 millas = 4,02 km          | 2,50 millas = 4,02 km          | Sí
# 10   | 1 / -5         | -5,00 km = -3,11 millas        | -5,00 km = -3,11 millas        | Sí
# 11   | 1 / abc        | Valor no válido (vuelve menú)  | Valor no válido (vuelve menú)  | Sí
# 12   | 3 / (vacío)    | Valor no válido (vuelve menú)  | Valor no válido (vuelve menú)  | Sí
# 13   | 5              | Opción no válida               | Opción no válida               | Sí
# 14   | a              | Opción no válida               | Opción no válida               | Sí
# 15   | (vacío)        | Opción no válida               | Opción no válida               | Sí
# 16   | 0              | Fin del programa               | Fin del programa               | Sí
#
# REGISTRO DE EJECUCIONES
#   1ª ejecución (programa original de UT02_A09): casos 1-10 y 13-16 correctos.
#     Caso 11: No -> el programa terminó con
#              ValueError: could not convert string to float: 'abc'
#     Caso 12: No -> el programa terminó con
#              ValueError: could not convert string to float: ''
#   Corrección: cada lectura con float() se protege con try/except ValueError;
#     si el valor no es numérico se muestra "Valor no válido" y se vuelve al menú.
#   2ª ejecución (este programa): se repitieron los 16 casos y todos son correctos.

# Constante de conversion de kilometros a millas
KM_A_MILLAS = 0.621371

# Variable de control del bucle (se inicializa distinta de "0" para entrar)
opcion = ""

# Bucle controlado por su condicion hasta elegir salir (0)
while opcion != "0":
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    opcion = input("Opción: ").strip()

    match opcion:
        case "1":
            # Leer kilometros permitiendo coma decimal y convertir a millas
            try:
                km = float(input("Kilómetros: ").replace(",", "."))
                millas = km * KM_A_MILLAS
                km_texto = "{:.2f}".format(km).replace(".", ",")
                millas_texto = "{:.2f}".format(millas).replace(".", ",")
                print(km_texto + " km = " + millas_texto + " millas")
            except ValueError:
                print("Valor no válido")

        case "2":
            # Leer millas permitiendo coma decimal y convertir a kilometros
            try:
                millas = float(input("Millas: ").replace(",", "."))
                km = millas / KM_A_MILLAS
                millas_texto = "{:.2f}".format(millas).replace(".", ",")
                km_texto = "{:.2f}".format(km).replace(".", ",")
                print(millas_texto + " millas = " + km_texto + " km")
            except ValueError:
                print("Valor no válido")

        case "3":
            # Leer grados Celsius permitiendo coma decimal y convertir a Fahrenheit
            try:
                celsius = float(input("Grados Celsius: ").replace(",", "."))
                fahrenheit = celsius * 9 / 5 + 32
                celsius_texto = "{:.2f}".format(celsius).replace(".", ",")
                fahrenheit_texto = "{:.2f}".format(fahrenheit).replace(".", ",")
                print(celsius_texto + " °C = " + fahrenheit_texto + " °F")
            except ValueError:
                print("Valor no válido")

        case "4":
            # Leer grados Fahrenheit permitiendo coma decimal y convertir a Celsius
            try:
                fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                celsius = (fahrenheit - 32) * 5 / 9
                fahrenheit_texto = "{:.2f}".format(fahrenheit).replace(".", ",")
                celsius_texto = "{:.2f}".format(celsius).replace(".", ",")
                print(fahrenheit_texto + " °F = " + celsius_texto + " °C")
            except ValueError:
                print("Valor no válido")

        case "0":
            # Mensaje de salida al elegir la opcion 0
            print("Fin del programa")

        case _:
            # Cualquier otra opcion distinta de 0..4
            print("Opción no válida")