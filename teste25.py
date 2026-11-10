def estoque_por_autor(livros):
    # Escreva sua lógica aqui e devolva o dicionário com return
    estoque = {}
    for i in livros:
        if i["em_estoque"] > 0:
            if i["autor"] in estoque:
                estoque[i["autor"]] += i["em_estoque"]
            else:
                estoque[i["autor"]] = i["em_estoque"]
        else:
            if i["autor"] not in estoque:
                estoque[i["autor"]] = 0
    return estoque


# Teste a sua função com outros valores:
livros = [
    {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "em_estoque": 4},
    {"titulo": "Memórias Póstumas de Brás Cubas", "autor": "Machado de Assis", "em_estoque": 0},
    {"titulo": "Vidas Secas", "autor": "Graciliano Ramos", "em_estoque": 2},
    {"titulo": "A Hora da Estrela", "autor": "Clarice Lispector", "em_estoque": 0},
]
print(estoque_por_autor(livros))
