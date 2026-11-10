def contar_vendas(ids):
    # Escreva sua lógica aqui e devolva o dicionário com return
    vendas = {}
    for id_livros in ids:
        if id_livros in vendas:
            vendas[id_livros] += 1
        else:
            vendas[id_livros] = 1

    return vendas


# Teste a sua função com outros valores:
print(contar_vendas([1, 3, 1, 10, 3, 1]))
