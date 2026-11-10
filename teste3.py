num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
num3 = int(input("Enter the third number: "))

num_lista = [num1, num2, num3]
num_lista.sort()

print ("Os números digitados são: ", num_lista)
print("o maior número é: ", num_lista[2])
print ("O segundo maior número é: ", num_lista[1])
print ("O menor número é: ", num_lista[0])