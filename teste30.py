class animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def fazer_som(self):
         return "Som de animal"

class cachorro(animal):
    def nome(self):
        return self.nome
    
    def idade(self):
        return self.idade

    def fazer_som(self):
        return f"O {self.nome} latiu!"

class gato(animal):
    def nome(self):
        return self.nome
    
    def idade(self):
        return self.idade

    def fazer_som(self):
        return f"O {self.nome} miou!"

print(cachorro("Thor", 2).fazer_som())

print(gato("pipoca", 1).fazer_som())