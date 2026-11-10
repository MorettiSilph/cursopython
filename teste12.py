IP = input("Digite o endereço_IP: ")
novo_IP = ""

for i in IP:
    if i == ".":
        novo_IP += "[.]"
    else:
        novo_IP += i

print("O novo endereço IP é:", novo_IP)
