# Classe do heroi (atributos + metodos)

class heroi:
    def __init__(self,nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo

# Função com estrutura de decisão
def atacar(self):
    if self.tipo == "Mago":
        return f"{self.nome} usou uma magia poderosa!"
    elif self.tipo == "Guerreiro":
        return f"{self.nome} usou sua espada!"
    elif self.tipo == "Monge":
        return f"{self.nome} usou artes marciais!"
    elif self.tipo == "Ninja":
        return f"{self.nome} usou sua shuriken!"
    else:
        return f"{self.nome} não tem um ataque especial."
    
    
