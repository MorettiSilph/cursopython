my_array = [1,1,2,3,4,7,2,3,4,5]

dicionary = {}

for item in my_array:
    if item not in dicionary:
        dicionary[item] = 1
    else:
        dicionary[item] += 1

for key, value in dicionary.items():
    if value >= 2:
        print("True")
    else:
        print("False")