def id_faltando(ids):
    # n é o maior número que deveria existir
    n = len(ids) + 1
    # Escreva sua lógica aqui e devolva o número que falta com return
    soma = sum(ids)
    soma_total = n * (n + 1) // 2

    return soma_total - soma


# Teste a sua função com outros valores:
print(id_faltando([3, 1, 4]))
