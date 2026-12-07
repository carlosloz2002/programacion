#a) int("15") + 5
print(int("15") + 5)
#b) int(7.8)
print(int(7.8))
#c) int(-7.8)
print(int(-7.8))
#d) float("2.50")
print(int(2.50))
#e) str(3) * 3
print(str(3) * 3)
#f) round(4.5)
print(round(4.5))
#g) round(5.5)
print(round(5.5))
#h) round(3.14159,3)
print(round(3.1459,3))
#i) True + True + 0.5
print(True + True + 0.5)
#j) bool("0")
print(bool(0))
#k) int("7.0")
print(int(7.0))
#l) float("1,5")
print(float("1.5"))

# Parte B: Conversión de Celsius a Fahrenheit

# 1. Leemos el dato introducido por el usuario
texto = input("Temperatura en °C: ")[cite: 1]

# 2. Reemplazamos la coma decimal por un punto (por si introducen "21,5")
#    y lo convertimos a número decimal (float)
celsius = float(texto.replace(",", "."))

# 3. Aplicamos la fórmula de Fahrenheit: F = C * 9 / 5 + 32
fahrenheit = celsius * 9 / 5 + 32

# 4. Mostramos el resultado
print(f"Temperatura en °F: {fahrenheit}")






