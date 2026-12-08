sirilico = input("Enter the path to the sirilico file: ")

for letra in sirilico:
    if letra == "a":
        print("The letter 'a' is present in the path.")
        break
    else:
        print("The letter 'a' is not present in the path.")
        break