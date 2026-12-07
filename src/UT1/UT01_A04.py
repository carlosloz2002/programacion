"""Muestra el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)
# Crear entorno virtual:
# py -m venv prueba\.venv

# Activar entorno virtual en PowerShell:
# .\prueba\.venv\Scripts\Activate.ps1

# Ejecutar programa:
# python .\UT01_A04.py

# Desactivar entorno virtual:
# deactivate

# Ejecutar fuera del entorno virtual:
# py .\UT01_A04.py

# Resultado con entorno virtual: True
# Resultado sin entorno virtual: False