limite = int(input("digite um número desejado: "))
soma = 0

for i in range(1, limite + 1):
    soma += i
    
print("A soma dos números de 1 a", limite, "é:", soma)