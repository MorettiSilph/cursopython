class Livro:
    def __init__(self, titulo, autor, preco, quantidade):
        # Guarde cada valor em um atributo do objeto, por exemplo: self.titulo = titulo
        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        self.quantidade = quantidade
        pass

    def valor_em_estoque(self):
        # Devolva o preço multiplicado pelo estoque (use os atributos do self)
        return self.preco * self.quantidade


# Teste a sua classe com outros valores:
livro = Livro("Dom Casmurro", "Machado de Assis", 29.9, 4)
print(livro.valor_em_estoque())
