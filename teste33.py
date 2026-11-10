class Livro:
    def __init__(self, titulo, autor, preco):
        self.titulo = titulo
        self.autor = autor
        self.preco = preco

    def descricao(self):
        return self.titulo + ", de " + self.autor

    def frete(self):
        return 9.9


# Escreva aqui a classe Ebook, que herda de Livro:
class Ebook(Livro):
    def frete(self):
        return 0.0

    def descricao(self):
        return self.titulo + ", de " + self.autor + " (e-book)"

# Teste as suas classes com outros valores:
livro = Livro("Dom Casmurro", "Machado de Assis", 29.9)
print(livro.descricao(), livro.frete())
# Quando a classe Ebook estiver pronta, apague o # das duas linhas abaixo:
# ebook = Ebook("Dom Casmurro", "Machado de Assis", 19.9)
# print(ebook.descricao(), ebook.frete())
