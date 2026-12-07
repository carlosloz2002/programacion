"""UT02_A13. Lectura validada de notas entre 0 y 10."""


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""
    # Escribe aquí la lectura validada, como en E5.5
    valida = False
    nota = 0.0

    while not valida:
        entrada = input("Nota (0-10): ").strip()
        try:
            # Permite introducir decimales tanto con coma como con punto
            nota = float(entrada.replace(",", "."))
        except ValueError:
            # Mensaje si la entrada no se puede convertir a numero real
            print(entrada + " no es un número.")
        else:
            # Comprueba que la nota este dentro del rango permitido
            if nota < 0 or nota > 10:
                print("La nota debe estar entre 0 y 10.")
            else:
                valida = True

    return nota


# Programa principal: lee las tres notas y muestra la media
print("Notas de las tres actividades")
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3
media_texto = "{:.2f}".format(media).replace(".", ",")
print("Nota media: " + media_texto)