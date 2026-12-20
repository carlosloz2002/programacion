"""Comprueba la instalación de Python y del IDE."""

import platform
import sys

print("Versión de Python:", platform.python_version())
print("Intérprete:", sys.executable)
print("Sistema:", platform.system(), platform.release())

if sys.prefix != sys.base_prefix:
    print("Entorno virtual: Sí")
else:
    print("Entorno virtual: No")
