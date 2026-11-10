array = list(map(int, input("Digite uma lista de números com alguns iguais e um unico separados por espaço: ").split()))
conta = 0

for i in array:
    if array.count(i) == 1:
        print(i)
        conta += 1

if conta == 1:
    print("o unico numero que aparece apenas uma vez na lista é:", i)
else:
    print("Não há um único número que apareça apenas uma vez na lista.")