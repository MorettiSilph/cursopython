import math


def caixas_necessarias(quantidade_de_livros, livros_por_caixa):
    # Escreva sua lógica aqui e devolva a quantidade de caixas com return
    if quantidade_de_livros <= 0 or livros_por_caixa <= 0:
        return 0
    else:
        return math.ceil(quantidade_de_livros/livros_por_caixa)


# Teste a sua função com outros valores:
print(caixas_necessarias(10, 4))
