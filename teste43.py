my_string = "HALLO EveryNyan"
contador = 0

for letra in my_string:
    if letra.isupper():
        contador += 1

if contador == len(my_string):
    print("Todas as letras são maiúsculas.")
else:
    print("Nem todas as letras são maiúsculas.")