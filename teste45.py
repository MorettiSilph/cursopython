my_array = [3, 2, 3, 2, 3]

n = len(my_array)

majority_element = n/2

dicionary = {}

for iten in my_array:
    if iten not in dicionary:
        dicionary[iten] = 1
    else:
        dicionary[iten] += 1

print(dicionary)

for chave, valor in dicionary.items():
    if valor >= majority_element:
        print(chave)
