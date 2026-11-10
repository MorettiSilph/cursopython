def gerar_slug(titulo):
    slug = ""
    
    # Monte o slug a partir do título e devolva com return
    for i in titulo:
        if i == " ":
            slug += "-"
        elif i == ",":
            slug += ""
        elif i == ":":
            slug += ""

        else: 
            slug += i
    return slug


# Teste a sua função com outros valores:
print(gerar_slug("grande sertao: veredas"))