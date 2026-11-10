tarefas = {}

def adicionar_tarefa(nome):
    if nome in tarefas:
        return "Tarefa já existe."
    else:
        tarefas[nome] = False
        return f"Tarefa '{nome}' adicionada com sucesso!!"

def listar_tarefas(tarefas):
    if not tarefas:
        return "Nenhuma tarefa cadastrada."
    else:
        resultado = "Tarefas cadastradas:"
        for nome, concluida in sorted(tarefas.items(), key=lambda item: item[0]):
            status = "✅Concluída" if concluida else "❌Pendente"
            resultado += f"\n- {nome} [{status}]"
        return resultado

def remover_tarefa(nome):
    if nome in tarefas:
        del tarefas[nome]
        return f"Tarefa '{nome}' removida com sucesso!"
    else:
        return "Tarefa não encontrada."

def marcar_concluida(nome):
    if nome in tarefas:
        tarefas[nome] = True
        return f"Tarefa '{nome}' marcada como concluída!"
    else:
        return "Tarefa não encontrada."

def exibir_menu():
    return (
        "1. Adicionar tarefa\n"
        "2. Listar tarefas\n"
        "3. Remover tarefa\n"
        "4. Marcar tarefa como concluída\n"
        "5. Sair\n"
    )

def main():
    while True:
        print(exibir_menu())
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            nome = input("Digite o nome da tarefa: ").strip()
            print(adicionar_tarefa(nome))
        elif opcao == "2":
            print(listar_tarefas(tarefas))
        elif opcao == "3":
            nome = input("Digite o nome da tarefa para ser removida: ").strip()
            print(remover_tarefa(nome))
        elif opcao == "4":
            nome = input("Digite o nome da tarefa concluída: ").strip()
            print(marcar_concluida(nome))
        elif opcao =="5":
            print("Saindo do programa.")
            break

if __name__ == "__main__":
    main()