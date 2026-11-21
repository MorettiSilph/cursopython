from fastapi import FastAPI, HTTPException

app = FastAPI()

lista = {}

@app.get("/listar")
def listar_tarefa():
    if not lista:
        return {"Mensagem": "Sem tarefas existentes"}
    else:
        return {"Tarefas": lista}

@app.post("/adicionar")
def adicionar_tarefa(nome: str, descricao: str, concluida: bool):
    if nome in lista:
        raise HTTPException(status_code=400, detail="Tarefa já existente")
    else:
        lista[nome] = {"nome": nome, "descrição": descricao, "concluida": concluida}
        return {"Mensagem": "Tarefa criada com sucesso"}

@app.put("/atualizar/{nome}")
def atualizar_tarefa(nome: str,concluida: bool):
    tarefa = lista.get(nome)
    if not nome:
        raise HTTPException(status_code=400, detail="Tarefa inexistente")
    else:
        if nome:
            tarefa["nome"] = nome
        if concluida:
            tarefa["concluida"] = concluida
        
        return {"Mensagem": "Status da tarefa modificado com sucesso"}

@app.delete("/deletar/{nome}")
def deletar(nome: str):
    if nome not in lista:
        raise HTTPException(status_code=400, detail="Tarefa inexistente")
    else:
        del lista[nome]
        return {"Mensagem": "Tarefa deletada com sucesso"}