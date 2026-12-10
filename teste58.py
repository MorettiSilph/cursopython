from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
import secrets

app = FastAPI()
security = HTTPBasic()

usuario = "ADM"
senha = "ADM"

class Livro(BaseModel):
    id: int
    titulo: str
    autor: str
    ano: int

livros = []

def autenticar(credentials: HTTPBasicCredentials = Depends(security)):
    
    is_usuario_correct = secrets.compare_digest(credentials.username, usuario)
    is_senha_correct = secrets.compare_digest(credentials.password, senha)

    if not (is_usuario_correct and is_senha_correct):
        raise HTTPException(
            status_code = 401,
            detail = "credenciais inválidas",
            headers = {"WWW-Authenticate": "Basic"}
        )


@app.get("/listar")
def listar_livro(page: int = 1, size: int = 10, order: str = "titulo", credentials: HTTPBasicCredentials = Depends(autenticar)):
    if page < 1 or size < 1:
        raise HTTPException(status_code=400, detail="Página ou tamanho inválido")

    if order not in ["titulo", "autor", "ano"]:
        raise HTTPException(status_code=400, detail="Ordem invalida. Use 'titulo', 'autor' ou 'ano'.")

    start = (page - 1) * size
    end = start + size

    ordenado = sorted(livros, key=lambda x: getattr(x, order))

    livros_pag = [
        {"id": livro.id,"titulo": livro.titulo, "autor": livro.autor, "ano": livro.ano}
        for livro in ordenado[start:end]
    ]

    return {
        "page": page, 
        "size": size, 
        "order": order, 
        "livros": livros_pag
        }

@app.post("/adicionar")
def adicionar_livro(livro: Livro, credentials:HTTPBasicCredentials = Depends(autenticar)):
    for item in livros:
        if item.id == livro.id:
            raise HTTPException(status_code=403, detail="livro já existe")
    
    livros.append(Livro(
        id = livro.id,
        titulo = livro.titulo,
        autor = livro.autor,
        ano = livro.ano
    ))

    return {"message": "livro adicionado com sucesso"}

@app.put("/atualizar/{id}")
def atualizar(id: int, livro: Livro, credentials: HTTPBasicCredentials = Depends(autenticar)):
    for libro in livros:
        if id == livro.id:
            libro.titulo = livro.titulo
            libro.autor = livro.autor
            libro.ano = livro.ano
            raise HTTPException(status_code = 200, detail="Livro atualizado")
        

@app.delete("/deletar/{id}")
def deletar(id: int, credentials: HTTPBasicCredentials = Depends(autenticar)):
    for livro in livros:
        if livro.id == id:
            livros.remove(livro)
            raise HTTPException(status_code = 200, detail="livro deletado")
        return {"message": "livro não encontrado"}