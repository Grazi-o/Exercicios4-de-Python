import random

# Progrma que tenta adivinhar o número que você escolheu
numero = int(input("Digite um número de 0 à 5: "))

# variável que armazena um random.randrange que sorteia um número de 0 à 5
adivinha = random.randrange(0, 5)

# condição para dizer se o número sorteado é igual ao número que o usuário sorteou
if (adivinha == numero) :
    print(f"Escolhi o número {adivinha}. Acertei!")
else :
    print(f"Escolhi o número {adivinha}. Errei")
