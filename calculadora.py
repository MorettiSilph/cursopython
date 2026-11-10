print("Escolha a operação:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = input("Digite o número da operação desejada: ")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Continue o código
if opcao == "1" or "2" or "3" or "4":
    if opcao == "1":
        print("Resultado:", num1 + num2)

    if opcao == "2":
        print("Resultado:", num1 - num2)

    if opcao == "3":
        print("Resultado:", num1 * num2)

    if opcao == "4":
        try:
            print(num1 / num2)
        except ZeroDivisionError:
            print("Não é possivel divisão por ZERO.")

if opcao != "1" or "2" or "3" or "4":
    print("Operação inválida") 
