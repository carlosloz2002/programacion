
"""Factura alineada en formato europeo"""

# Componentes

precio_portatil = 849
precio_raton = 19.95
precio_monitor = 189.90
# Unidades

uds_portatil = 1
uds_raton = 2
uds_monitor = 2

# Cálculos globales

importe_portatil = uds_portatil * precio_portatil
importe_raton = uds_raton * precio_raton
importe_monitor = uds_monitor * precio_monitor
Base_imponible = (precio_portatil * uds_portatil)+(precio_monitor * uds_monitor)+(precio_raton * uds_raton)
IVA = Base_imponible * 0.21
Total = Base_imponible + IVA

# cadena de str
base_str = f"{Base_imponible:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
iva_str = f"{IVA:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
total_str = f"{Total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# Pintado de la cabecera

print(f"{'Concepto':<16} {'Uds.':<6} {'Precio':>10} {'Importe':>12}")
print("-" * 48)

# Pintado de los productos (cambiando el punto decimal por coma con .replace())

print(f"{'Portátil':<16} {uds_portatil:<6} {f'{precio_portatil:.2f}':>8} €  {f'{importe_portatil:.2f}':>10} €".replace('.', ','))
print(f"{'Ratón':<16} {uds_raton:<6} {f'{precio_raton:.2f}':>8} €  {f'{importe_raton:.2f}':>10} €".replace('.', ','))
print(f"{'Monitor':<16} {uds_monitor:<6} {f'{precio_monitor:.2f}':>8} €  {f'{importe_monitor:.2f}':>10} €".replace('.', ','))

print("-" * 48)

# Para los totales (que llevan separador de miles), intercambiamos comas y puntos:
# f"{val:,.2f}" genera "1,268.70" y el replace lo convierte en "1.268,70"


print(f"{'Base imponible':<34} {base_str:>10} €")
print(f"{'IVA (21 %)':<34} {iva_str:>10} €")
print(f"{'Total':<34} {total_str:>10} €")