"""UT02_A15. Cajero automático simplificado con excepciones personalizadas."""


class SaldoInsuficienteError(Exception):
    """Se lanza cuando se intenta retirar un importe mayor que el saldo disponible."""


class ImporteNoValidoError(ValueError):
    """Se lanza cuando el importe introducido es cero o negativo."""


def formatear_euros(cantidad):
    """Devuelve una cantidad con dos decimales y coma decimal seguida de ' €'."""
    return "{:.2f}".format(cantidad).replace(".", ",") + " €"


# Saldo inicial en euros
saldo = 100.0
opcion = ""

while opcion != "0":
    print("1. Ingresar  2. Retirar  3. Consultar saldo  0. Salir")
    opcion = input("Opción: ").strip()

    match opcion:
        case "1":
            try:
                importe = float(input("Importe: ").replace(",", "."))
                if importe <= 0:
                    raise ImporteNoValidoError(
                        "Importe no válido: el importe debe ser mayor que 0"
                    )
                saldo = saldo + importe
                print("Operación realizada")
            except ValueError as error:
                if isinstance(error, ImporteNoValidoError):
                    print(error)
                else:
                    print("Error: el importe se escribe con cifras")

        case "2":
            try:
                importe = float(input("Importe: ").replace(",", "."))
                if importe <= 0:
                    raise ImporteNoValidoError(
                        "Importe no válido: el importe debe ser mayor que 0"
                    )
                if importe > saldo:
                    raise SaldoInsuficienteError(
                        "Saldo insuficiente: el saldo es " + formatear_euros(saldo)
                    )
                saldo = saldo - importe
                print("Operación realizada")
            except ValueError as error:
                if isinstance(error, ImporteNoValidoError):
                    print(error)
                else:
                    print("Error: el importe se escribe con cifras")
            except SaldoInsuficienteError as error:
                print(error)

        case "3":
            print("Saldo: " + formatear_euros(saldo))

        case "0":
            print("Gracias por usar el cajero")

        case _:
            print("Opción no válida")