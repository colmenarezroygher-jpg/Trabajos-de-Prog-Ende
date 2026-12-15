
#prestamo.py

"""Calcula el capital total de cuotas"""

#Variables
capital = 12000
interes_anual = 4.5
anios = 5
i = interes_anual / 100 / 12
n = anios * 12 #Meses
cuota = capital * i / (1 - (1 + i) ** -n)
total = cuota * n #Ganancias

#prints
print(cuota)
print(total - capital)

#triangulo.py

# Programa

"""Calcula el area"""

# Variables
base = 7
altura = 4

# Calcula base por altura entre dos
area = base * altura / 2

# Muestra el área
print(area)