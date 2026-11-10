class Livro:
    def __init__(self, titulo, autor, preco, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        self.quantidade = quantidade

    def valor_em_estoque(self):
        return self.preco * self.quantidade


class Estoque:
    def __init__(self):
        # Crie aqui o atributo self.livros com uma lista vazia
        self.livros = []
        pass

    def adicionar(self, livro):
        # Coloque o livro no final da lista self.livros
        self.livros.append(livro)
        pass

    def valor_total(self):
        # Some o valor_em_estoque() de cada livro da lista
        return sum(livro.valor_em_estoque() for livro in self.livros)

    def titulos_esgotados(self):
        # Devolva a lista com os títulos dos livros com quantidade igual a 0
        return [livro.titulo for livro in self.livros if livro.quantidade == 0]


# Teste a sua classe com outros valores:
loja = Estoque()
loja.adicionar(Livro("Dom Casmurro", "Machado de Assis", 29.9, 4))
loja.adicionar(Livro("A Hora da Estrela", "Clarice Lispector", 32.0, 0))
print(loja.valor_total())
print(loja.titulos_esgotados())
