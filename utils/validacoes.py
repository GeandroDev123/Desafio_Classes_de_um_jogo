# Validações simples (uso de decisões e operadores).

def validar_tipo(tipo):
    tipos_validos = ["Mago", "Guerreiro", "Monge", "Ninja"]
    if tipo in tipos_validos:
        return True
    else:
        return False
