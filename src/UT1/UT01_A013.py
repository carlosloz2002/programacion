"""Datos de un estudiante"""

# Pide el nombre, la edad y las notas de tres actividades
Nombre = input("Nombre: ")
edad = int(input("Edad: "))

# Se remplaza la coma por un punto para permitir decimales con coma
nota1 = float(input("Nota 1: ").replace(",", "."))
nota2 = float(input("Nota 2: ").replace(",", "."))
nota3 = float(input("Nota 3: ").replace(",", "."))

#Realiza los cálculos correspondientes
edad_futura = edad + 1
nota_media = (nota1 + nota2 + nota3) / 3

# Muestra el saludo personalizado, la edad futura y la nota media
print("Hola,", Nombre, "El año que viene tendrás", edad_futura, "años")
print("Tu nota media es", nota_media)