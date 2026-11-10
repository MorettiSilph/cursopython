numeros = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10]

total = len(numeros)
soma = sum(numeros)

soma_tot = total * (total + 1) // 2

print(soma_tot - soma)