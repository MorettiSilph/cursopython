from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
import secrets

class Tarefa(BaseModel):
    nome: str
    descricao: str
    concluida: bool = False

app = FastAPI()
security = HTTPBasic()

usuario = "ADM"
senha = "ADM"

lista = []

def autenticar(credentials: HTTPBasicCredentials = Depends(security)):
    is_usuario_correto = secrets.compare_digest(credentials.username, usuario)
    is_senha_correta = secrets.compare_digest(credentials.password, senha)

    if not (is_usuario_correto and is_senha_correta):
        raise HTTPException(
            status_code = 401,
            detail = "Usuário ou senha incorretos",
            headers = {"WWW-Authenticate": "Basic"}
        )

@app.get("/listar")
def listar_tarefa(page: int = 1, size: int = 10, order: str = "nome", credentials: HTTPBasicCredentials = Depends(autenticar)):
    if page < 1 or size < 1:
        raise HTTPException(status_code=400, detail="página ou tamanho inválido")

    if order not in ["nome", "descricao"]:
        raise HTTPException(status_code=400, detail="Ordem inválida. Use 'nome' ou 'descricao'.")

    if not lista:
        raise HTTPException(status_code=404, detail="Nenhuma tarefa encontrada")

    start = (page - 1) * size
    end = start + size
    
    tarefas_ordenadas = sorted(lista, key=lambda x: getattr(x, order))
    
    tarefas_pag = [
            {"nome": tarefa.nome, "descricao": tarefa.descricao, "concluida": tarefa.concluida}
            for tarefa in tarefas_ordenadas[start:end]
    ]

    return {
        "page": page,
        "size": size,
        "total_tarefas": len(lista),
        "tarefas": tarefas_pag
    }
   

@app.post("/adicionar")
def adicionar_tarefa(tarefa: Tarefa, credentials: HTTPBasicCredentials = Depends(autenticar)):
    for item in lista:
        if item.nome == tarefa.nome:
            raise HTTPException(status_code=403, detail="Tarefa já existente")

    lista.append(Tarefa(
        nome = tarefa.nome,
        descricao = tarefa.descricao,
        concluida = tarefa.concluida
    ))

    return {"Mensagem": "Tarefa criada com sucesso"}
        
@app.put("/atualizar/{nome}")
def atualizar_tarefa(nome: str, credentials: HTTPBasicCredentials = Depends(autenticar)):
    tarefa = next((item for item in lista if item.nome == nome), None)
    
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")

    tarefa.concluida = True
    return {"Mensagem": "Status da tarefa modificado com sucesso"}

@app.delete("/deletar/{nome}")
def deletar(nome: str, credentials: HTTPBasicCredentials = Depends(autenticar)):
    tarefa = next((item for item in lista if item.nome == nome), None)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa inexistente")
    else:
        lista.remove(tarefa)
        return {"Mensagem": "Tarefa deletada com sucesso"}