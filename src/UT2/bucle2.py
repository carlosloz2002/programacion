"""Muestra el menor divisor mayor que 1 de un número (sin saltos)."""

numero = int(input("Número (mayor que 1): "))
divisor = 2

# El bucle se ejecuta mientras no encuentre divisor y no rebase el número
while divisor < numero and numero % divisor != 0:
    divisor += 1

print("Menor divisor:", divisor)