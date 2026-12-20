"""UT03_A03. Formulario de registro de una aplicación (Parte A)."""

LONGITUD_MINIMA = 4
EDAD_MINIMA = 14


def comprobar_usuario(nombre: str) -> None:
    """Lanza ValueError si el nombre tiene menos de LONGITUD_MINIMA caracteres
    o contiene algún espacio. Si es válido, no hace nada."""
    if len(nombre) < LONGITUD_MINIMA:
        raise ValueError(f"debe tener al menos {LONGITUD_MINIMA} caracteres")
    if " " in nombre:
        raise ValueError("no puede contener espacios")


def leer_usuario() -> str:
    """Pide el nombre de usuario hasta que es válido y lo devuelve."""
    nombre = ""
    valido = False
    while not valido:
        nombre = input("Usuario: ")
        try:
            comprobar_usuario(nombre)
            valido = True
        except ValueError as error:
            print(f"Usuario no válido: {error}")
    return nombre


def leer_edad(minima: int = EDAD_MINIMA) -> int:
    """Pide la edad hasta que es un número entero no menor que `minima`."""
    edad = 0
    valida = False
    while not valida:
        try:
            edad = int(input("Edad: "))
        except ValueError:
            print("La edad se escribe con cifras.")
        else:
            if edad < minima:
                print(f"Debes tener al menos {minima} años.")
            else:
                valida = True
    return edad


usuario = leer_usuario()
edad = leer_edad()
print(f"Cuenta creada: {usuario} ({edad} años)")
