str = []

for i in range(4):
    string = input("Digite uma string: ")
    str.append(string)

print("As strings digitadas foram:", str)

str.sort()

print("As strings em ordem alfabética são:", str)