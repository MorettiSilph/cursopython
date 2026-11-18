def titulo_capitalizado(titulo):
    ligacao = ["de", "da", "do", "das", "dos", "e", "a", "o"]
    # 1. Separe as palavras do título
    palavras = titulo.split()
    # 2. Confira a primeira palavra: ela sempre começa com maiúscula
    if not palavras or not palavras[0][0].isupper():
        return False
    # 3. Confira as outras: maiúscula, ou uma palavra da lista ligacao
    for palavras in palavras[1:]:
        if palavras.lower() in ligacao:
            continue
        else:
            return False
    # 4. Devolva True ou False com return
    return True


# Teste a sua função com outros valores:
print(titulo_capitalizado("Memórias Póstumas de Brás Cubas"))
