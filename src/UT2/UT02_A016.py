"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15  # porcentaje

horas = int(input("Horas trabajadas: "))
assert horas >= 0, "Las horas trabajadas no pueden ser negativas"

if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra

# Aserciones de coherencia interna del calculo de horas
assert ordinarias + extra == horas, "La suma de ordinarias y extra debe igualar a horas"
assert ordinarias <= HORAS_ORDINARIAS, "Las horas ordinarias no pueden superar la jornada"
assert extra >= 0, "Las horas extra no pueden ser negativas"

bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

# Asercion de coherencia entre salario bruto y neto
assert neto <= bruto, "El salario neto no puede superar al salario bruto"

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print("Bruto: " + "{:.2f}".format(bruto).replace(".", ",") + " €")
print("Retención: " + "{:.2f}".format(retencion).replace(".", ",") + " €")
print("Neto: " + "{:.2f}".format(neto).replace(".", ",") + " €")

# Pruebas y observaciones solicitadas:
# 1) Error introducido en horas extra (por ejemplo, extra = -2):
#    Lo detecta la asercion: assert extra >= 0, "Las horas extra no pueden ser negativas"
#    y lanza AssertionError con el mensaje: "Las horas extra no pueden ser negativas".
#
# 2) Ejecucion con -0:
#    int("-0") vale 0 en Python. Con horas = 0, extra = 0 y ordinarias = 0:
#    las aserciones pasan y muestra 0 horas ordinarias, 0 horas extra, Bruto: 0,00 €,
#    Retención: 0,00 € y Neto: 0,00 €. (Si se hubiera puesto 'assert horas > 0',
#    habria fallado con -0; al usar 'horas >= 0', el 0 es valido).