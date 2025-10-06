import random

numero_aleatorio = random.randint(1,1000)

while True: 
    palpite = int(input("Tente adivinhar o numero de 1 a 1000:  "))
    if palpite == numero_aleatorio:
        print("Você acertou!")
        break
    elif palpite >= numero_aleatorio:
        print("O número é menor")
    else: print("O número é maior")