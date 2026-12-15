"""Mayor de 3 numeros y paridad"""


#inputs
primero = int(input("Primer numero: "))
segundo = int(input("Segundo numero: "))
tercero = int(input("Tercer numero: "))

#Parte A

if primero >= segundo and primero >= tercero:
    mayor = primero
elif segundo >= primero and segundo >= tercero:
    mayor = segundo
else:
    mayor = tercero
print("Es mayor", mayor)

#Parte B

if mayor % 2 == 0:
    print(mayor, "es par")
else:
    print(mayor, "es impar")

if mayor % 5 == 0:
    print(mayor, "es multiplo de 5")
