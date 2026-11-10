def numero_da_sorte(ids):
    numeros_da_sorte = [numero for numero in set(ids) if numero == ids.count(numero)]
    return max(numeros_da_sorte, default=-1)


# Teste a sua função com outros valores:
print(numero_da_sorte([2, 2, 3, 4]))
