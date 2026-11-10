class Livro:
    def __init__(self, titulo, preco):
        self.titulo = titulo
        self._preco = preco

    def get_preco(self):
        # Devolva o preço guardado em self._preco
        return self._preco

    def set_preco(self, novo_preco):
        # Troque self._preco por novo_preco, mas só se novo_preco for maior que 0
        if novo_preco > 0:
            self._preco = novo_preco

# Teste a sua classe com outros valores:
livro = Livro("Vidas Secas", 39.9)
livro.set_preco(-5)
print(livro.get_preco())
