# Ejercicios de Programación — Carlos Lozano Iglesias

Repositorio con los ejercicios de las unidades 1 y 2 del módulo de Programación.

- **Alumno:** Carlos Lozano Iglesias
- **Ciclo:** 1º Desarrollo de Aplicaciones Web (1DAW)

## Contenido

| Carpeta | Contenido |
|---|---|
| `src/UT1/` | Ejercicios de la unidad 1: funciones, condicionales y manejo de datos básicos (`UT01_A02.py` a `UT01_A15.py`). |
| `src/UT2/` | Ejercicios de la unidad 2: bucles y predicciones (`bucle1.py`, `bucle2.py`, `prediccion.py`) y ejercicios numerados (`UT02_A01.py` a `UT02_A018.py`), más un ejercicio extra (`UT02_A020.py`) y un ejercicio de repaso. |
## Cómo ejecutar los ejercicios

El entorno virtual **no** se incluye en el repositorio (carpeta `.venv/`, ignorada por Git). Para crearlo y usarlo:

```bash
python -m venv .venv
.venv\Scripts\activate          # PowerShell en Windows
python -m pip install -r requirements.txt   # si algún ejercicio tiene dependencias
```

Con el entorno activado, cada ejercicio se ejecuta con:

```bash
python src/UT1/UT01_A02.py
python src/UT2/UT02_A01.py
```

También se pueden abrir y ejecutar directamente desde PyCharm o desde VSCodium con el intérprete del `.venv` seleccionado.
Repositorio publicado en GitHub para la UT03 de Entornos de desarrollo.
