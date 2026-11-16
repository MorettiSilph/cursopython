def vendas_acumuladas(vendas):
    acumuladas = []
    # Escreva sua lógica aqui: um total para cada dia, em acumuladas
    total = 0
    for venda in vendas:
        total += venda
        acumuladas.append(total)
    return acumuladas


# Teste a sua função com outros valores:
vendas = [3, 5, 2, 4]
print(vendas_acumuladas(vendas))
print(vendas)  # a lista original deve continuar igual
