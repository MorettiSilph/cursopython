listar_livros = {}
emprestados = {}

def exibir_menu():
    menu = [
        "Adicionar livro", "Listar livros", "Atualizar estoque", "Remover livros",
        "Registrar emprestimo", "Exibir emprestimos", "Sair"
    ]
    for i, item in enumerate(menu, start=1):
        print(f"{i}-{item}")

def adicionar_livros():
    titulo = input("Digite o titulo Do Livro :").strip()
    autor = input("Digite o nome do autor :").strip()
    if not titulo or not autor:
        return "Título e autor são obrigatórios"
    try:
        quantidade = int(input("Quantidade de exemplares :"))
    except ValueError:
        return "Quantidade invalida"
    if quantidade < 0:
        return "Quantidade não pode ser negativa"
    listar_livros[titulo] = {"autor": autor, "quantidade": quantidade}
    return f"{titulo} registrado com sucesso"

def listar_livros_func():
    if not listar_livros:
        return "Nenhum Livro Cadastrado \n"
    return "\n".join(
        f"Titulo: {titulo} - Autor: {info['autor']} - Quantidade: {info['quantidade']}"
        for titulo, info in listar_livros.items()
    )

def atualizar_livro():
    titulo = input("Digite o titulo do livro desejado para atualizar :").strip()
    if titulo not in listar_livros:
        return f"{titulo} não cadastrado"
    try:
        nova_quantidade = int(input("Digite a nova quantidade dos exemplares: "))
    except ValueError:
        return "Quantidade invalida"
    if nova_quantidade < 0:
        print("A quantidade não pode ser negativa")
    else:
        listar_livros[titulo]["quantidade"] = nova_quantidade
        return f"Livro: {titulo} atualizado com sucesso"

def remover_livro():
    titulo = input("Digite o exemplar para remoção :").strip()
    if titulo in listar_livros:
        del listar_livros[titulo]
        return f"{titulo} removido com sucesso"
    else:
        return f"{titulo} não cadastrado"

def aluguel_livros():
    titulo = input("Digite o exemplar desejado para alugar :").strip()
    if titulo not in listar_livros:
        return "Livro não cadastrado"
    try:
        quantidade = int(input("Digite a quantidade desejada para alugar :"))
    except ValueError:
        return "Quantidade inválida"
    if quantidade <= 0:
        return "Quantidade deve ser maior que Zero"
    disponivel = listar_livros[titulo]["quantidade"]
    if quantidade > disponivel:
        return "Estoque insuficiente"
    listar_livros[titulo]["quantidade"] -= quantidade
    emprestados[titulo] = emprestados.get(titulo, 0) + quantidade
    return f"{titulo} emprestado com sucesso com {quantidade} quantia emprestada"

def alugados_livros():
    if not emprestados:
        return "Nenhum empréstimo registrado."
    return "\n".join(
        f"Título: {titulo}, Quantidade emprestada: {quantidade}"
        for titulo, quantidade in emprestados.items()
    )

def main():
    while True:
        exibir_menu()
        opcao = input("Qual operação desejada ?:")

        if opcao == "1":
            print(adicionar_livros())
        elif opcao == "2":
            print(listar_livros_func())
        elif opcao == "3":
            print(atualizar_livro())
        elif opcao == "4":
            print(remover_livro())
        elif opcao == "5":
            print(aluguel_livros())
        elif opcao == "6":
            print(alugados_livros())
        elif opcao == "7":
            print("Saindo do programa.")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()