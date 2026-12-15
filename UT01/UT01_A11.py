# Ejercicios

#Parte 1
"""
a) int("15") + 5
b) int(7.8)
c) int(-7.8)
d) float("2.50")
e) str(3) * 3
f) round(4.5)
g) round(5.5)
h) round(3.14159, 3)
i) True + True + 0.5
j) bool("0")
k) int("7.0")
l) float("1,5")
"""
#import _socket

#Predicciones

print(int("15") + 5) #a)seria 20
print(int(7.8)) #b)seria 7
print(int(-7.8)) #c)seria -7
print(float("2.50")) #d) seria 2.5
print(str(3) * 3) #e) seria 333
print(round(4.5)) #f) seria 4
print(round(5.5)) #g) seria 6
print(round(3.14159, 3)) #h) seria 3.142
print(True + True + 0.5) #i) seria 2.5
print(bool("0")) #j) seria True
#print(int("7.0")) #k) seria ValueError por ser un float en ves de un int
#print(float("1,5")) #l) seria ValueError por la ","

#Parte 2

temperatura_c = input("""Temperatura en °C: """)
celsius = float(temperatura_c.replace(",", "."))
fahrenheit = (celsius * 9 / 5 + 32)
