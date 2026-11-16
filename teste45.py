my_array = [3, 2, 3, 2, 3]

n = len(my_array)

majority_element = n/2

dicionary = {}

for item in my_array:
    if item not in dicionary:
        dicionary[item] = 1
    else:
        dicionary[item] += 1

print(dicionary)

for chave, valor in dicionary.items():
    if valor >= majority_element:
        print(chave)
