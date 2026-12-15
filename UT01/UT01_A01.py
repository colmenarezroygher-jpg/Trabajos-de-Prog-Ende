#Programa 1#

"""Convierte una cantidad de euros a dólares."""

TIPO_CAMBIO = 1.08

euros = 250
dolares = euros * TIPO_CAMBIO
print(euros, "euros son", dolares, "dólares")

#
#
#
#

#Programa 2#

"""Muestra la raíz cuadrada y el cuadrado de un número."""

import math

NUMERO = 49

if __name__ == "__main__":
    raiz = math.sqrt(NUMERO)
    cuadrado = NUMERO ** 2
    print("Raíz:", raiz)
    print("Cuadrado:", cuadrado)

#Programa 3#

"""Simula la tirada de un dado de seis caras."""

import random

CARAS = 6

if __name__ == "__main__":
    tirada = random.randint(1, CARAS)
    print("Ha salido un", tirada)

#Programa 4#

import math
RADIO=3
if __name__=="__main__":
   Area=math.pi*RADIO**2
   print ( "Área:",Area )