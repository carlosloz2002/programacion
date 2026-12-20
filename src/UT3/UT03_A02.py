"""UT03_A02. Entradas para un festival."""

DESCUENTO_CARNE_JOVEN = 0.20


def precio_entradas(numero: int, precio: float = 45.0, gastos: float = 2.50,
                    carne_joven: bool = False) -> float:
    """Devuelve el importe de `numero` entradas. Cada entrada cuesta su precio
    más los gastos de gestión; con carné joven el precio (no los gastos) tiene
    un descuento de DESCUENTO_CARNE_JOVEN."""
    if carne_joven:
        precio = precio * (1 - DESCUENTO_CARNE_JOVEN)
    return numero * (precio + gastos)


def formato_euros(importe: float) -> str:
    """Devuelve el importe con dos decimales, coma decimal y el símbolo €."""
    return f"{importe:.2f}".replace(".", ",") + " €"


generales = precio_entradas(2)
con_carne = precio_entradas(3, carne_joven=True)
abono_vip = precio_entradas(1, precio=120)
taquilla = precio_entradas(4, precio=30, gastos=0, carne_joven=True)

print(f"2 entradas generales: {formato_euros(generales)}")
print(f"3 entradas con carné joven: {formato_euros(con_carne)}")
print(f"1 abono VIP: {formato_euros(abono_vip)}")
print(f"4 entradas en taquilla con carné joven: {formato_euros(taquilla)}")
