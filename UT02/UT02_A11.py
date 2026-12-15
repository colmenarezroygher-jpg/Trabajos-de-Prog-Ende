"""Juego de piedra papel o tijera"""
import random
MAXIMO_DE_PARTIDA = 5
MENU = "1. Piedra   2. Papel  3. Tijera"

usuario = ""
piedra = 1
papel = 2
tijera = 3
cpu = random.randint(1, 3)


while usuario != cpu:
    print(MENU)
    usuario = int(input("Dime un numero(1-3): "))
    match cpu:
        case 1:
            if usuario >= piedra <= MAXIMO_DE_PARTIDA:
                print("Gana usuario")
                usuario += 1
            else:
                print("Gana cpu")
                cpu += 1
        case 2:
            if usuario >= papel <= MAXIMO_DE_PARTIDA:
                print("Gana usuario")
                usuario += 1
            else:
                print("Gana cpu")
                cpu += 1
        case 3:
            if usuario >= tijera <= MAXIMO_DE_PARTIDA:
                print("Gana usuario")
                usuario += 1
            else:
                print("Gana cpu")
                cpu += 1
        case 4:
            if usuario == cpu <= MAXIMO_DE_PARTIDA:
                print("Empate")
        case _:
            print("Opcion invalida")