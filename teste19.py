lista = [1, 2, 3, 3, 3, 3, 2, 5, 4, 5, 6, 8]
new_list = []
contador = 0

for i in lista:
	if i == lista.count(i):
		new_list += [i]
	else:
		contador += 1

if contador == len(lista):
	print("nenhum valor sortudo")
else: 
	print(f"o(s) numero(s) sortudo(s) são {set(new_list)}")