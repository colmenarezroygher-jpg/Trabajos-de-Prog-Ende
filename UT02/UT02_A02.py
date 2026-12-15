"""Precio de una entrada de cine"""

#Constantes
PRECIO_GENERAL = 9.0
PRECIO_REDUCIDO = 6.0
SUPLEMENTO = 1.0
DESCUENTO = 0.25

# Variables
edad = int(input("Dime tu edad: "))
dia = int(input("Dia de la semana(1-7): "))
precio_final = 0

if edad < 0 or dia < 1 or dia > 7:
    print("Dato no valido")
else:

    if edad < 12 or edad > 64:
        precio_final = PRECIO_REDUCIDO
    else:
        precio_final = PRECIO_GENERAL

        if dia == 6 or dia == 7:
            precio_final += SUPLEMENTO

    if dia == 3:
        precio_final -= precio_final * DESCUENTO

print(f"Edad: {edad}")
print(f"Dia de la semana: {dia}")
print(f"El precio de la entrada es: {precio_final:.2f}€".replace(".", ","))

