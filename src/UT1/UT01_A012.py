"""Cálculo de la cuota mensual de un préstamo para una hipoteca"""

# Variable del conjunto de bienes
capital = 12000 #euros
# Variable de los intereses a pagar anualmente
interes_anual = 4.5
# Variable de los años durante hay que pagar el prestamo
anios = 5


# Variable del tanto interes anual
i = interes_anual / 100 / 12
# Variable del numero de tiempo a pagar
n = anios * 12
# Variable de cuota mensula por usanso el sistema fránces
cuota = capital * i / (1 - (1 + i) ** -n)
# Variable el total a pagar y durante cunatos años
total = cuota * n

# Muestra la cuota mensual a pagar
print(cuota)
# Muestra el total a pagar de la hipoteca
print(total - capital)




"""Cálculo del área de un triángulo"""

base = 7 #centimetros
altura = 4 #centimetros
# Calculo del area del triángulo
area = base * altura / 2
# Muestra el área del triángulo
print(area)


