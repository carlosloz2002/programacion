"""Desglose de una cantidad de segundos"""
# Puedes cambiar este valor para probar diferentes cantidades
segundos_totales = 200000

# 1 y 3. Cálculo de días, horas, minutos y segundos usando // y %
dias = segundos_totales // 86400
resto_dias = segundos_totales % 86400

horas = resto_dias // 3600
resto_horas = resto_dias % 3600

minutos = resto_horas // 60
segundos = resto_horas % 60

# Mostrar el resultado por pantalla
print(f"{segundos_totales} segundos son {dias} días, {horas} h, {minutos} min y {segundos} s.")


# ==========================================================
# 2 y 3. COMPROBACIONES Y RESULTADOS EN COMENTARIOS
# ==========================================================

# Comprobación con 59 segundos:
# 59 segundos son 0 días, 0 h, 0 min y 59 s.

# Comprobación con 3600 segundos:
# 3600 segundos son 0 días, 1 h, 0 min y 0 s.

# Comprobación con 86399 segundos:
# 86399 segundos son 0 días, 23 h, 59 min y 59 s.

# Comprobación con 200000 segundos (Ampliado con días):
# 200000 segundos son 2 días, 7 h, 33 min y 20 s.
