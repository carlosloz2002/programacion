# ==============================================================================
"""UT01_A05. Tipos de datos básicos"""
# ==============================================================================

# ------------------------------------------------------------------------------
# Lista A: Valores
# ------------------------------------------------------------------------------

# Predicción: int
print(type(17))

# Predicción: float
print(type(-3.0))

# Predicción: str
print(type("17"))

# Predicción: str
print(type('False'))

# Predicción: bool
print(type(False))

# Predicción: NoneType
print(type(None))

# Predicción: float
print(type(1e3))

# Predicción: str
print(type(""))

# Predicción: int
print(type(0))

# Predicción: int
print(type(2_500))


# ------------------------------------------------------------------------------
# Lista B: Expresiones
# ------------------------------------------------------------------------------

# Predicción: int
print(type(7 + 2))

# Predicción: float
print(type(7 + 2.0))

# Predicción: float
print(type(8 / 2))

# Predicción: str
print(type("7" + "2"))

# Predicción: float
print(type(3 * 1.5))

# Predicción: int
print(type(True + 1))

# Expresión con error comentada:
# Predicción: Error (TypeError: can only concatenate str (not "int") to str)
# print(type("7" + 2))