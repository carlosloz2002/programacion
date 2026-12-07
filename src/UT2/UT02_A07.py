"""
UT02_A07. Triángulo de asteriscos y tablas de multiplicar
"""

# ==========================================
# Parte A. Triángulo de asteriscos
# ==========================================

# Leemos la altura del triángulo
altura = int(input("Altura: "))

# Bucle externo para recorrer cada fila (desde 1 hasta la altura)
for i in range(1, altura + 1):
    # Bucle interno para imprimir los asteriscos de la fila actual
    for j in range(i):
        print("*", end="")
    # Salto de línea al terminar cada fila
    print()

print()  # Línea en blanco de separación

# ==========================================
# Parte B. Tablas de multiplicar del 1 al 10
# ==========================================

# Bucle externo para recorrer cada tabla (del 1 al 10)
for tabla in range(1, 11):
    # Mostramos el título de cada tabla
    print("Tabla del", tabla)

    # Bucle interno para calcular y mostrar cada multiplicación (del 1 al 10)
    for i in range(1, 11):
        resultado = tabla * i
        # Mostramos los números alineados mediante formato en los prints
        print(tabla, "x", i, "=", resultado)

    # Línea en blanco para separar las tablas (excepto si se prefiere continuo,
    # pero el enunciado pide separada por una línea en blanco)
    print()