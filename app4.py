#app.py com mudanças sem usar Dicionários

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Tarefa(BaseModel):
    nome: str
    descricao: str
    concluida: bool

app = FastAPI()

lista = []

@app.get("/listar")
def listar_tarefa():
    if not lista:
        return {"Mensagem": "Sem tarefas existentes"}
    return {"Tarefas": lista}


@app.post("/adicionar")
def adicionar_tarefa(tarefa: Tarefa):
    for item in lista:
        if item.nome == tarefa.nome:
            raise HTTPException(status_code=403, detail="Tarefa já existente")

    lista.append(Tarefa(
        nome = tarefa.nome,
        descricao = tarefa.descricao,
        concluida = False
    ))

    return {"Mensagem": "Tarefa criada com sucesso"}
        
@app.put("/atualizar/{nome}")
def atualizar_tarefa(nome: str):
    tarefa = next((item for item in lista if item.nome == nome), None)
    
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")

    tarefa.concluida = True
    return {"Mensagem": "Status da tarefa modificado com sucesso"}

@app.delete("/deletar/{nome}")
def deletar(nome: str):
    tarefa = next((item for item in lista if item.nome == nome), None)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")
    else:
        lista.remove(tarefa)
        return {"Mensagem": "Tarefa deletada com sucesso"}