def genero_majoritario(generos):
    contagem = {}
    # 1. Conte quantas vezes cada gênero aparece
    # 2. Procure um gênero que aparece mais da metade das vezes
    # 3. Devolva esse gênero, ou "nenhum", com return
    for gen in generos:
        if gen not in contagem:
            contagem[gen] = 1
        else:
            contagem[gen] += 1
    for genero, quantidade in contagem.items():
        if quantidade > len(generos) / 2:
            return genero
    return "nenhum"


# Teste a sua função com outros valores:
print(genero_majoritario(["romance", "poesia", "romance"]))
