menu = ["soma", "subtração", "multiplicação", "divisão", "sair"]
for i in range(5):
    print(f"{i + 1} . {menu[i]}")
escolha = input("Escolha uma opção: ")

while True:  
    if escolha == "1":
        try:
            resultado = (lambda x,y : x + y)(float(input("Digite o primeiro número: ")), float(input("Digite o segundo número: ")))
            print(f"O resultado da soma é: {resultado}")
            break
        except ValueError:
            print("Erro: Por favor, digite um número válido.")
    elif escolha == "2":
        try:
            resultado = (lambda x,y : x - y)(float(input("Digite o primeiro número: ")), float(input("Digite o segundo número: ")))
            print(f"o resultado da subtração é: {resultado}")
            break
        except ValueError:
            print("Erro: Por favor, digite um número válido.")
    elif escolha == "3":
        try:
            resultado = (lambda x,y : x * y)(float(input("Digite o primeiro número: ")), float(input("Digite o segundo número: ")))
            print(f"O resultado da multiplicação é: {resultado}")
            break
        except ValueError:
            print("Erro: Por favor, digite um número válido.")
    elif escolha == "4":
        try:
            resultado = (lambda x,y : x / y)(float(input("Digite o primeiro número: ")), float(input("Digite o segundo número: ")))
            print(f"O resultado da divisão é: {resultado}")
            break
        except ZeroDivisionError:
            print("Erro: Divisão por zero não é permitida.")
        except ValueError:
            print("Erro: Por favor, digite um número válido.")
    elif escolha == "5":
        print("Saindo do programa.")
        break