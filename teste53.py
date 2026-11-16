def isbns_repetidos(isbns):
    vistos = set()
    repetidos = set()
    # Percorra os ISBNs e preencha os conjuntos
    for isb in isbns:
        if isb in vistos:
            repetidos.add(isb)
        else:
            vistos.add(isb)

    # No final, devolva uma lista em ordem crescente com return
    return sorted(repetidos)


# Teste a sua função com outros valores:
print(isbns_repetidos(["9788535902771", "9788508040011", "9788535902771"]))
