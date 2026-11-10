num1 = input("Digite um numero válido : ")
try:
        num1 = float(num1)
        num2 = 2 / num1
        print(f"o resultado da divisão é {num2}")
except ValueError :
    print("Entrada inválida, digite um número válido")
except ZeroDivisionError:
    print("Não é possível dividir por zero")