"""Cajero automatico simplificado"""


class SaldoInsuficienteError(Exception):
    """No dispones del saldo suficiente"""


class ImporteNoValidoError(ValueError):
    """No dispones del importe suficiente"""


MENU = "1, ingresar; 2, retirar; 3, consultar; 0, salir;"
print(MENU)

saldo = 100.00
opcion = ""

while opcion != "0":