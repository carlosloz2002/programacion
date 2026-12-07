"""Bucles con continue: predice la salida."""

# Bucle 1
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()
# Salida: 1 3 5 7


# Bucle 2
total = 0
for n in range(1, 6):
    if n == 3:
        continue
    total += n
print("Total:", total)
# Salida: Total: 12


# Bucle 3
consonantes = 0
for letra in "programa":
    if letra in "aeiou":
        continue
    consonantes += 1
print("Consonantes:", consonantes)
# Salida: Consonantes: 5