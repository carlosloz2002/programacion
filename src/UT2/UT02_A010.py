# --- PARTE A: Numeros primos de 2 a n ---
n = int(input("Primos hasta: "))

# Bucle externo que recorre cada numero candidato desde 2 hasta n
for num in range(2, n + 1):
    es_primo = True
    divisor = 2

    # Comprueba si existe algun divisor exacto entre 2 y num - 1
    while divisor * divisor <= num and es_primo:
        if num % divisor == 0:
            es_primo = False
        divisor = divisor + 1

    # Imprime en la misma linea separado por espacios
    if es_primo:
        print(num, end=" ")

# Salto de linea al terminar la serie de primos
print()


# --- PARTE B: Cantidad de cifras y suma de digitos ---
numero = int(input("Número entero positivo: "))

# Guardamos una copia para no perder el numero original al dividir entre 10
aux = numero
cifras = 0
suma = 0

# Extraemos digito a digito con % 10 y avanzamos con // 10
while aux > 0:
    digito = aux % 10
    suma = suma + digito
    cifras = cifras + 1
    aux = aux // 10

print(str(numero) + " tiene " + str(cifras) + " cifras, que suman " + str(suma))