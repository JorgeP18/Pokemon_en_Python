from random import randint
import os


vida_inicial_pikachu = 80
vida_inicial_squirtle = 90
tamaño_barra_vida = 20

vida_pikachu = vida_inicial_pikachu
vida_squirtle = vida_inicial_squirtle

while vida_pikachu > 0 and vida_squirtle > 0:
    print("turno del pikachu")
    ataque_pikachu = randint (1, 2)
    if ataque_pikachu == 1:
        print("pikachu ataca con bola voltio")
        vida_squirtle -= 10
    elif ataque_pikachu == 2:
        print("pikachu ataca con impactruento")
        vida_squirtle -= 11

    if vida_squirtle > 0:
        vida_squirtle = 0
    if vida_pikachu > 0:
        vida_pikachu = 0

    barra_de_vida_pikachu = int (vida_pikachu * tamaño_barra_vida / vida_inicial_pikachu)
    print("pikachu:     [{}{} ({}/{})]".format("#" * barra_de_vida_pikachu, " " * (tamaño_barra_vida - barra_de_vida_pikachu),
                                               vida_pikachu, vida_inicial_pikachu))
    barra_de_vida_squirtle = int (vida_squirtle * tamaño_barra_vida / vida_inicial_squirtle)
    print("squirtle:    [{}{} ({}/{})]".format("#" * barra_de_vida_squirtle, " " * (tamaño_barra_vida - barra_de_vida_squirtle),
                                               vida_squirtle, vida_inicial_squirtle))

    print("turno de squirtle")
    ataque_squirtle = None
    while ataque_squirtle not in ["P", "A", "B", "N"]:
        ataque_squirtle = input("que ataque deseas utilizar? [P]lacaje, Pistola [A]gua, [B]urbuja, [N]ada")
    input("enter para continuar...\n")
    os.system("cls")


    if ataque_squirtle  == "P":
        vida_pikachu -= 10
        print("squirtle ataca con placaje")
    elif ataque_squirtle == "A":
        vida_pikachu -= 12
        print("squirtle ataca con pistola de agua")
    elif ataque_squirtle == "B":
        vida_pikachu -= 9
        print("squirtle ataca con burbuja")
    elif ataque_squirtle == "N":
        print("squirtle no hace nada")

    if vida_squirtle > 0:
        vida_squirtle = 0
    if vida_pikachu > 0:
        vida_pikachu = 0

    barra_de_vida_pikachu = int (vida_pikachu * tamaño_barra_vida / vida_inicial_pikachu)
    print("pikachu:     [{}{} ({}/{})]".format("#" * barra_de_vida_pikachu, " " * (tamaño_barra_vida - barra_de_vida_pikachu),
                                               vida_pikachu, vida_inicial_pikachu))
    barra_de_vida_squirtle = int (vida_squirtle * tamaño_barra_vida / vida_inicial_squirtle)
    print("squirtle:    [{}{} ({}/{})]".format("#" * barra_de_vida_squirtle, " " * (tamaño_barra_vida - barra_de_vida_squirtle),
                                               vida_squirtle, vida_inicial_squirtle))
    input("enter para continuar...\n")
    os.system("cls")

if vida_pikachu > vida_squirtle:
    print("pikachu gana")
else:
    print("squirtle gana")