"""Correo de notas totales"""

#Variable
nombre = input("Escribe tu nombre: ")
edad = int(input("Introduce tu edad: "))
edad_proxima = edad + 1
nota_1 = 7.5
nota_2 = 3
nota_3 = 10
nota_totales = (nota_1 + nota_2 + nota_3) / 3

#prints
print("Hola buenas",nombre)
print("El proximo año tendras:",edad_proxima,"años")
print("Tu nota media es de:",nota_totales)