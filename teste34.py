class Livro:
    def __init__(self, titulo, autor, preco):
        self.titulo = titulo
        self.autor = autor
        self.preco = preco

    def descricao(self):
        return self.titulo + ", de " + self.autor

    def frete(self):
        return 9.9


class Ebook(Livro):
    def descricao(self):
        return self.titulo + ", de " + self.autor + " (e-book)"

    def frete(self):
        return 0


def frete_total(itens):
    # Some o frete de cada item da lista, chamando item.frete()
    itens_frete = [item.frete() for item in itens]
    return sum(itens_frete)


# Teste a sua função com outros valores:
carrinho = [
    Livro("Dom Casmurro", "Machado de Assis", 29.9),
    Ebook("Vidas Secas", "Graciliano Ramos", 24.9),
    Livro("O Cortiço", "Aluísio Azevedo", 27.5),
]
print(frete_total(carrinho))
