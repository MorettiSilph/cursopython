menu = ["Soma", "Subtração", "Divisão", "Multiplicação", "Sair"]

for i in range(4):
    print(f"{i + 1} - {menu[i]}")
opcao = int(input("Digite a operação desejada: "))

while True:
    if opcao == 1:
        try:
            resultado = (lambda x, y: x + y)(float(input("Digite o primeiro número: ")), float(input("Digite o Segundo número desejado: ")))
            print(f"O resultado é: {resultado}")
            break
        except ValueError:
            print("Valor inválido")
    elif opcao == 2:
        resultado = (lambda x, y: x - y)(float(input("Digite o primeiro número: ")), float(input("Digite o Segundo número desejado: ")))
        print(f"O resultado é: {resultado}")
        break
    elif opcao == 3:
        try:
            resultado = (lambda x, y: x / y)(float(input("Digite o primeiro número: ")), float(input("Digite o Segundo número desejado: ")))
            print(f"O resultado é: {resultado}")
            break
        except ZeroDivisionError:
            print("Valor inválido")
    elif opcao == 4:
        resultado = (lambda x, y: x * y)(float(input("Digite o primeiro número: ")), float(input("Digite o Segundo número desejado: ")))
        print(f"O resultado é: {resultado}")
        break
    else:
        print("Opção inválida")
        break