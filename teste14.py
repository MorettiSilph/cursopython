numeros = list(map(int, input("Digite uma lista de números separados por espaço: ").split()))

soma = 0

for i in numeros:
    if numeros.count(i) == 1:
        soma += i

print("A soma dos números que aparecem apenas uma vez na lista é:", soma)