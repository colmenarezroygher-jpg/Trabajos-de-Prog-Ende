"""Calculadora de cuatro operaciones"""

#Variables
primer_numero = float(input("Dime un numero: ").replace(",","."))
segundo_numero = float(input("Dime otro numero: ").replace(",","."))
operacion = input("Dime una operacion(+ - * /): ")

#Match operacion
match operacion:
    case "+":
        print(f"Resultado: {primer_numero + segundo_numero:.2f}".replace(".",","))
    case "-":
        print(f"Resultado: {primer_numero - segundo_numero:.2f}".replace(".",","))
    case "*" | "x":
        print(f"Resultado: {primer_numero * segundo_numero:.2f}".replace(".",","))
    case "/":
        print(f"Resultado: {primer_numero / segundo_numero:.2f}".replace(".",","))
    case _:
        print("Operacion no valida",operacion)