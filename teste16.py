numeros = list(map(int, input("Digite 6 números separados por espaço: ").split()))
numeros.sort()

soma = numeros[0] + numeros[5]

print("A soma do menor e do maior número da lista é:", soma)