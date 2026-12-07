"""Precio de una entrada de cine"""

# Definición de constantes
PRECIO_GENERAL = 9.0
PRECIO_REDUCIDO = 6.0
SUPL_FIN_SEMANA = 1.0
DESC_MIERCOLES = 0.25 # 25% de descuento

# Lectura de la edad y el día de la semana
edad = int(input("Edad: "))
dia = int(input("Dia de la semana (1 = lunes ... 7 = domingo): "))

# Validación de datos
if edad < 0 or dia < 1 or dia > 7:
    print("El numero es invalido")
else:
    # 1. Determinar el precio base según la edad
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO
    else:
        precio = PRECIO_GENERAL


    # 2. Aplicar modificaciones según el día de la semana
    # Sábado (6) y domingo (7): suplemento de 1 € en el precio general
    if dia == 6 or dia == 7:
        precio = precio + SUPL_FIN_SEMANA
    # Miércoles (3): 25% de descuento en todas las entradas
    elif dia == 3:
        precio = precio - (precio * DESC_MIERCOLES)

    # Formatear el resultado con coma decimal y 2 decimales
    precio_texto = "%.2f" % precio
    precio_texto = precio_texto.replace(".",",")
    print("Precio de la entrada: ", precio_texto, "€")
