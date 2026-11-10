numeros = list(map(int, input("Digite uma lista de números separados por espaço: ").split()))

for i in numeros:
    if i % 2 == 0:
        print(f"{i} é par")
    else:
        print(f"{i} é impar")