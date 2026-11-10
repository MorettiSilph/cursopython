class moldpoke:
    def __init__(self, nome, altura, peso, tipo, hp, ataque):
        self.nome = nome
        self.altura = altura
        self.peso = peso
        self.tipo = tipo
        self.hp = hp
        self.ataque = ataque


    def mostrar_nome(self):
        print(f"Nome do Pokemon: {self.nome}")

    def mostrar_altura(self):
        print(f"Altura do Pokemon: {self.altura} m")

    def mostrar_peso(self):
        print(f"Peso do Pokemon: {self.peso} kg")

    def mostrar_tipo(self):
        print(f"Tipo do Pokemon: {self.tipo}")

    def mostrar_hp(self):
        print(f"HP do Pokemon: {self.hp}")

    def mostrar_ataque(self):
        print(f"Ataque do Pokemon: {self.ataque}")


pikachu = moldpoke(input("Digite o nome do Pokemon: "), float(input("Digite a altura do Pokemon: ")), float(input("Digite o peso do Pokemon: ")), input("Digite o tipo do Pokemon: "), int(input("Digite o HP do Pokemon: ")), int(input("Digite o ataque do Pokemon: ")))
charizard = moldpoke("Charizard", 1.7, 90.5, "Fogo/Voador", 780, 84)
Lucario = moldpoke("Lucario", 1.4, 57, "Lutador/Aço", 890, 110)

pikachu.mostrar_nome()
charizard.mostrar_nome()
Lucario.mostrar_nome()