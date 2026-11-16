def media_sem_extremos(notas):
    # 1. Crie uma cópia ordenada das notas (sem mudar a lista recebida)
    nova_nota = sorted(notas)
    # 2. Deixe de fora a primeira (menor) e a última (maior)
    nova_nota.remove(nova_nota[0])
    nova_nota.remove(nova_nota[-1])
    # 3. Devolva a média das notas que sobraram com return
    media = 0
    for medias in nova_nota:
        media += medias
    
    return media / len(nova_nota)


# Teste a sua função com outros valores:
notas = [8, 2, 9, 7, 10]
print(media_sem_extremos(notas))
print(notas)  # a lista original deve continuar igual
