menu = [
    "Soma", "Subtração", "Multiplicação", "Divisão"
]
for i in range(4):
    print(f"{i + 1} - {menu[i]}")
opcao = int(input("Qual a operação desejada ? "))

while True:
    if opcao == 1:
        try:
            resultado = (lambda x,y : x + y)(float(input("Digite o primeiro valor :")), float(input("Digite o segundo valor :")))
            print(f"o resultado é : {resultado}")
            break
        except ValueError:
            print("Valor invalido")
    elif opcao == 2:
        resultado = (lambda x,y : x - y)(float(input("Digite o primeiro valor :")), float(input("Digite o segundo valor :")))
        print(f"o resultado é :{resultado}")
        break
    elif opcao == 3:
        resultado = (lambda x,y : x * y)(float(input("Digite o primeiro valor :")), float(input("Digite o segundo valor : ")))
        print(f"o resultado é :{resultado}")
        break
    else:
        try:
            resultado = (lambda x,y : x / y)(float(input("Digite o primeiro valor :")), float(input("Digite o segundo valor : ")))
            print(f"o resultado é :{resultado}")
            break
        except ZeroDivisionError:
            print("Valor invalido")