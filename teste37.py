def decorator(func):
    def wrapper():
        print("Executando a função decorada...")
        func()
        print("Função decorada executada com sucesso!")
    return wrapper

@decorator
def despedida():
    print("Adeus! Até a próxima!")


def cheguei():
    print("Olá! Cheguei!")

cheguei()
despedida()