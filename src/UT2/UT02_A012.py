# Lectura y division segura con manejo de excepciones (try / except / else / finally)
try:
    # Convertir coma decimal a punto para interpretar numeros reales en Python
    dividendo = float(input("Dividendo: ").replace(",", "."))
    divisor = float(input("Divisor: ").replace(",", "."))

    # Realizar la division; si divisor es 0, lanza ZeroDivisionError sin usar if
    cociente = dividendo / divisor
except ValueError:
    # Se ejecuta si input() no se puede convertir a float
    print("Error: escribe los números con cifras")
except ZeroDivisionError:
    # Se ejecuta si se intenta dividir entre cero
    print("Error: el divisor no puede ser 0")
else:
    # Solo se ejecuta si no hubo ninguna excepcion en try
    cociente_texto = "{:.2f}".format(cociente).replace(".", ",")
    print("Cociente: " + cociente_texto)
finally:
    # Se ejecuta siempre, haya habido error o no
    print("Operación terminada")