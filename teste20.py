estoque = {}


def exibir_menu():
    return (
        "1. Adicionar Produto\n"
        "2. Listar Produtos\n"
        "3. Remover Produto\n"
        "4. Atualizar quantidade\n"
        "5. Sair\n"
    )


def adicionar_produto(nome):
    nome = nome.strip()
    if not nome:
        return "\nNome do produto inválido"
    if nome in estoque:
        return "\nProduto existente"

    estoque[nome] = 0
    return f"\n{nome} adicionado com sucesso"


def remover_produto(nome):
    nome = nome.strip()
    if nome in estoque:
        del estoque[nome]
        return f"\nproduto: {nome}, removido com sucesso"
    return "\nproduto não encontrado"


def listar_produtos(listar):
    if not listar:
        return "\nSem produtos cadastrados"

    produtos_registrados = "\nEsses são os produtos atualmente cadastrados:"
    for nome, quantidade in sorted(listar.items(), key=lambda item: item[0]):
        produtos_registrados += f"\n- {nome}: {quantidade}"
    return f"{produtos_registrados} \n"


def atualizar(nome):
    nome = nome.strip()
    if nome not in estoque:
        return "produto não encontrado\nw"

    try:
        quantidade = int(input(f"\n Qual a nova quantidade do produto '{nome}'? "))
    except ValueError:
        return "\nQuantidade inválida\n"

    if quantidade < 0:
        return "\na quantidade não pode ser negativa"

    estoque[nome] = quantidade
    return f"\nquantidade de {nome} atualizada com sucesso"

def main():
    while True:
        print(exibir_menu())
        opcao = input("Qual opção desejada? ").strip()

        if opcao == "1":
            nome = input("\nDigite o nome do produto para cadastro: ").strip()
            print(adicionar_produto(nome))
        elif opcao == "2":
            print(listar_produtos(estoque))
        elif opcao == "3":
            nome = input("\nDigite o nome do produto para remoção do sistema: ").strip()
            print(remover_produto(nome))
        elif opcao == "4":
            nome = input("\nDigite o nome do produto para atualizar quantidade: ").strip()
            print(atualizar(nome))
        elif opcao == "5":
            print("\nSaindo do sistema")
            break
        else:
            print("\nOpção inválida")


if __name__ == "__main__":
    main()