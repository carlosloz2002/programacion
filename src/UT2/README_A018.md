# UT02_A18. Localización de un error con el depurador

## Enunciado

El programa `temperaturas.py` debería mostrar la **temperatura mínima** de varios días, pero con las temperaturas 12, 9 y 15 muestra `0`.

## Ejecución del programa original

```
Número de días: 3
Día 1: 12
Día 2: 9
Día 3: 15
Temperatura mínima: 0
```

## Depuración

Se pone un **punto de ruptura en la línea 9** (`if temperatura < minima:`) y se observan las variables `dia`, `temperatura` y `minima` cada vez que el depurador se detiene.

### Tabla de traza del programa original (entradas: 3, 12, 9, 15)

| Vuelta | dia | temperatura | minima (en línea 9) | ¿temperatura < minima? | minima al final |
|:------:|:---:|:-----------:|:-------------------:|:----------------------:|:---------------:|
| 1 | 1 | 12.0 | 0 | 12 < 0 → False | 0 |
| 2 | 2 | 9.0  | 0 | 9 < 0 → False  | 0 |
| 3 | 3 | 15.0 | 0 | 15 < 0 → False | 0 |

Tras la tercera vuelta, `dia` vale 4. Como `4 <= 3` es falso, el programa sale del bucle y muestra `0`.

## Causa del error

`minima` empieza valiendo `0`, que no es ninguna de las temperaturas introducidas. Si todas las temperaturas son mayores que 0, la condición `temperatura < minima` nunca se cumple. Por eso `minima` no se actualiza y el programa muestra el valor inicial en lugar de la mínima real.

## Corrección

Se mantiene la estructura del programa y solo cambia la condición de la **línea 9**:

```python
if dia == 1 or temperatura < minima:
```

En la primera vuelta, `minima` toma siempre la primera temperatura. A partir de ahí solo se sustituye por otra menor.

### Tabla de traza del programa corregido (mismas entradas)

| Vuelta | dia | temperatura | minima (en línea 9) | Condición del if | minima al final |
|:------:|:---:|:-----------:|:-------------------:|:----------------:|:---------------:|
| 1 | 1 | 12.0 | 0    | dia == 1 → True         | 12.0 |
| 2 | 2 | 9.0  | 12.0 | 9 < 12 → True           | 9.0  |
| 3 | 3 | 15.0 | 9.0  | False or 15 < 9 → False | 9.0  |

> **Alternativa descartada:** se podría cambiar la línea 5 por `minima = float("inf")`. Pero si el número de días es 0, el programa mostraría `inf`.

## Casos de prueba

| Caso | Entradas | Salida esperada | Original | Corregido |
|:----:|----------|-----------------|----------|-----------|
| 1 | 3 / -2, 5, -7 | Temperatura mínima: -7.0 | Temperatura mínima: -7.0 ✅ | Temperatura mínima: -7.0 ✅ |
| 2 | 3 / 12, 9, 15 | Temperatura mínima: 9.0  | Temperatura mínima: 0 ❌     | Temperatura mínima: 9.0 ✅  |

- **Caso 1:** el original funcionaba porque hay temperaturas menores que 0.
- **Caso 2:** muestra el error porque todas las temperaturas son positivas.

Los dos casos se han comprobado con el programa corregido.

## Archivos

- `UT02_A18.py`: programa corregido, con la traza, la causa y los casos de prueba en comentarios al final, para que la línea 9 siga coincidiendo con el punto de ruptura.