from fastapi import FastAPI, HTTPException

app = FastAPI()

lista = []

@app.get("/listar")
def listar_tarefa():
    if not lista:
        return {"Mensagem": "Sem tarefas existentes"}
    return {"Tarefas": lista}


@app.post("/adicionar")
def adicionar_tarefa(nome: str, descricao: str):
    for tarefa in lista:
        if tarefa["nome"] == nome:
            raise HTTPException(status_code=403, detail="Tarefa já existente")
    lista.append({"nome": nome, "descricao": descricao, "concluida": False})
    return {"Mensagem": "Tarefa criada com sucesso"}
        
@app.put("/atualizar/{nome}")
def atualizar_tarefa(nome: str):
    tarefa = next((item for item in lista if item["nome"] == nome), None)
    
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")

    tarefa["concluida"] = True
    return {"Mensagem": "Status da tarefa modificado com sucesso"}

@app.delete("/deletar/{nome}")
def deletar(nome: str):
    tarefa = next((item for item in lista if item["nome"] == nome), None)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")
    else:
        lista.remove(tarefa)
        return {"Mensagem": "Tarefa deletada com sucesso"}