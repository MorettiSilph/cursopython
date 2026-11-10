class MoldePoke:
    #metodo = função
    #metodo construtor
    #self tem a responsabilidade de armazenar e manipular os atributos da classe
    def __init__(self, nome, tipo, ataque, hp, altura, peso):
        self.nome = nome
        self.tipo = tipo
        self.ataque = ataque
        self.hp = hp
        self.altura = altura
        self.peso = peso

    def mostrar_nome(self, nome):
        print(f"Nome do Pokemon: {self.nome}")
        