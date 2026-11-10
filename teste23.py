def vendidos_uma_vez(ids):
    # Escreva sua lógica aqui e devolva a lista com return
    conta = 0
    resultado = []

    for i in ids:
        if ids.count(i) == 1:
            print(i)
            conta += 1
            resultado.append(i)
    return resultado

# Teste a sua função com outros valores:
print(vendidos_uma_vez([2, 5, 2, 8, 1, 5]))
