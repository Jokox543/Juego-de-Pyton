

import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Vas a tener que adivinar el número")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("Te pasaste de intentos boludo, mejor la proxima.")
        break

    entrada = input("Decime un número del 1 al 99: ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("VAMOOOOO, GANASTE CAMPEON")
        adivinado = True
    elif numero < numero_secreto:
        print("Un poco mas arriba, te quedaste corto")
    else:
        print("Te pasaste, el número es más bajo")

    cant_intentos +=1



