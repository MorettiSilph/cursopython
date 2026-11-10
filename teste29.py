# polimorfismo OBs: algo proximo de adaptação, ou seja, a mesma função 
# se comporta de maneira diferente dependendo do objeto que a chama.

class Animal:
    def falar(self):
        pass

class Cachorro(Animal):
    def falar(self):
        return "Au Au!"

class Gato(Animal):
    def falar(self):
        return "Miau!"

animais = [Cachorro(), Gato()]

for animal in animais:
    print(animal.falar())