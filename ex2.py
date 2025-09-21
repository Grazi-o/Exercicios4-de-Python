# Pegando o km e a hora que o carro saiu da empresa
km = int(input("Digite o km que o carro saiu da empresa: "))
hora = int(input("Digite a hora em que o carro saiu da empresa: "))
# Pegando o km e a hora que o carro chegou na empresa
km_chegada = int(input("Digite o km em que o carro chegou na empresa: "))
hora_chegada = int(input("Digite a hora em que o carro chegou na empresa: "))
# Pegando a velocidade que o carro estava
velocidade = int(input("Digite a velocidade que o carro estava: "))

# Calculando o quanto foi gasto de km e hora
calc_km = km_chegada - km
calc_hora = hora_chegada - hora

# Mostrando os calculos
print(f"O carro percorreu {calc_km}km e gastou {calc_hora} horas")

# Caso a velocidade em que o carro estava ultrapassou 80km ele multiplica o valor ultrapassado por 10
if velocidade >= 80 :
    multa = (velocidade - 80) * 10

# Mostrando o preço da multa
print(f"A multa foi de R${multa}")
