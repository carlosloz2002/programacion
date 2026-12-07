"""Pide la contraseña hasta que se escribe la correcta (sin saltos)."""

CLAVE = "python26"
intentos = 0

# Lectura anticipada antes de entrar al bucle
texto = input("Contraseña: ")
intentos += 1

while texto != CLAVE:
    print("Contraseña incorrecta")
    texto = input("Contraseña: ")
    intentos += 1

print("Acceso concedido en el intento", intentos)