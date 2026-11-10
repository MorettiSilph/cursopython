try:
    num = int(input("Digite o número: "))
    num = str(num)
    num_invertido = num[::-1]

    if str(num) == num_invertido:
        print("O número é um palíndromo.")
    else:
        print("O número não é um palíndromo.")
except ValueError:
    print("Entrada inválida. Por favor, digite um número.")
