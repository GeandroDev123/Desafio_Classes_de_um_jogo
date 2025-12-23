# Ponto de entrada do programa (laço de repetição + objetos).

from models.heroi import heroi 
from utils.validacoes import validar_tipo
from services.batalha import executar_ataque

herois = []

while True:
    nome = input("Digite o nome do herói: ")
    idade = input("Digite a idade do herói: ")
    tipo = input("Digite o tipo do herói (Mago, Guerreiro, Monge, Ninja): ")

    if validar_tipo(tipo):
        heroi_novo = heroi(nome, idade, tipo)
        herois.append(heroi_novo)
        print(f"Herói {nome} do tipo {tipo} criado com sucesso!")
    else:
        print("Tipo de herói inválido. Tente novamente.")   