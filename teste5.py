notas = []

print("Digite as quatro notas do aluno:")

notas.append(float(input("Digite a primeira nota: ")))
notas.append(float(input("Digite a segunda nota: ")))
notas.append(float(input("Digite a terceira nota: ")))
notas.append(float(input("Digite a quarta nota: ")))
media = (notas[0] + notas[1] + notas[2] + notas[3]) / 4

if media >= 7:
    print("Aprovado com média: ", media)
elif media > 5 and media < 7:
    print("Recuperação com média: ", media)
elif media <= 5:
    print("Reprovado com média: ", media)

if media >= 10:
    print("Parabéns! Você obteve a nota máxima!")