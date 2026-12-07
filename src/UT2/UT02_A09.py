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
            km = float(input("Kilómetros: ").replace(",", "."))
            millas = km * KM_A_MILLAS
            km_texto = "{:.2f}".format(km).replace(".", ",")
            millas_texto = "{:.2f}".format(millas).replace(".", ",")
            print(km_texto + " km = " + millas_texto + " millas")

        case "2":
            # Leer millas permitiendo coma decimal y convertir a kilometros
            millas = float(input("Millas: ").replace(",", "."))
            km = millas / KM_A_MILLAS
            millas_texto = "{:.2f}".format(millas).replace(".", ",")
            km_texto = "{:.2f}".format(km).replace(".", ",")
            print(millas_texto + " millas = " + km_texto + " km")

        case "3":
            # Leer grados Celsius permitiendo coma decimal y convertir a Fahrenheit
            celsius = float(input("Grados Celsius: ").replace(",", "."))
            fahrenheit = celsius * 9 / 5 + 32
            celsius_texto = "{:.2f}".format(celsius).replace(".", ",")
            fahrenheit_texto = "{:.2f}".format(fahrenheit).replace(".", ",")
            print(celsius_texto + " °C = " + fahrenheit_texto + " °F")

        case "4":
            # Leer grados Fahrenheit permitiendo coma decimal y convertir a Celsius
            fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
            celsius = (fahrenheit - 32) * 5 / 9
            fahrenheit_texto = "{:.2f}".format(fahrenheit).replace(".", ",")
            celsius_texto = "{:.2f}".format(celsius).replace(".", ",")
            print(fahrenheit_texto + " °F = " + celsius_texto + " °C")

        case "0":
            # Mensaje de salida al elegir la opcion 0
            print("Fin del programa")

        case _:
            # Cualquier otra opcion distinta de 0..4
            print("Opción no válida")