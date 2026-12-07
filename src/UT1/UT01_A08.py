""" Conversión de unidades con constantes """

#Definición de constantes
METROS_POR_KM = 1000
KM_POR_MILLA = 1.609344

# Definición de la variable de distancia inicial y variables de resultados
distancia_maraton_km = 42.195
distancia_maraton_metros = distancia_maraton_km * METROS_POR_KM
distancia_maraton_millas = distancia_maraton_km * KM_POR_MILLA

# 3. Título de varias líneas con triples comillas que incluye la palabra "maratón" entre comillas dobles

titulo_programa = """

==============================================
UT01_A08 - Conversión de Unidades
Cálculo de las distancia oficial de "maratón"
==============================================
"""
print(titulo_programa)

# 4. Mostrar cada resultado con la unidad, un tabulador (\t) y el valor
print(f"Metros:\t{distancia_maraton_metros}")
print(f"Millas:\t{distancia_maraton_millas}")

# Mostrar la ruta coma cadena raw

ruta_trabajo = r"C:\DAW\ut01"
print(f"Ruta trabajo:\t{ruta_trabajo}")
