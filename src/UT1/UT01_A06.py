"""Calcula el precio final de un producto con descuento."""

precio_base = 80
porcentaje_descuento = 15
importe_descuento = precio_base * porcentaje_descuento / 100
precio_final = precio_base - importe_descuento

print("Precio final:", precio_final)

# ==============================================================================
# Clasificación de identificadores (Parte A):
# ==============================================================================
# - precio_final: Válido y adecuado (snake_case)
# - _contador: Válido pero desaconsejado (empieza por guion bajo, uso privado)
# - for: No válido (palabra reservada de Python)
# - anio_nacimiento: Válido y adecuado (descriptivo y normativo)
# - MAX_ALUMNOS: Válido y adecuado (convención estándar para constantes)
# - PrecioFinal: Válido pero desaconsejado (CamelCase reservado para clases)
# - total$: No válido (contiene el símbolo $)
# - For: Válido pero desaconsejado (confuso al ser similar a la palabra reservada for)
# - x1: Válido pero desaconsejado (poco descriptivo)
# - 1er_premio: No válido (empieza por un número)
# - importe total: No válido (contiene espacios en blanco)
# - len: Válido pero desaconsejado (oculta la función integrada len de Python)
# - nombre-alumno: No válido (contiene un guion interpretado como resta)