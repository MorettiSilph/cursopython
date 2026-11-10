#yield serve para criar geradores.
# É parecido com um return, mas não devolve tudo de uma vez.
# Ele entrega um valor por vez e mantém o estado da função.
# ajuda a utilizar menos memoria

def count_function():
    yield 1
    yield 2
    yield 3

contador = count_function()

print(next(contador))  # Saída: 1
print(next(contador))  # Saída: 2
print(next(contador))  # Saída: 3