
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from typing import Optional
import secrets
import os

app = FastAPI(
    title="Api De Livros",
    description="Api para gerenciar catalogo",
    version="1.0.0",
    contact={
        "name": "Moretti",
        "email": "kaioalves100000@gmail.com",
    }
)

meu_usuario = "ADM"
minha_senha = "ADM"

security = HTTPBasic()

lib = {}

class libros(BaseModel):
    nome_livro: str
    autor: str
    ano: int

def autenticar_usuario(credentials: HTTPBasicCredentials = Depends(security)):
    is_username_correct = secrets.compare_digest(credentials.username, meu_usuario)
    is_password_correct = secrets.compare_digest(credentials.password, minha_senha)

    if not (is_username_correct and is_password_correct):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Basic"},
        )

@app.get("/meuslivros")
def get_livros(page: int =1 , limite: int = 10, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if page < 1 or limite < 1:
        raise HTTPException(status_code=400, detail="Página ou limite inválido")

    if not lib:
        raise HTTPException(status_code=404, detail="Nenhum livro encontrado")

    start = (page - 1) * limite
    end = start + limite

    livros_pag = [
        {"id": id_livro, "nome_livro": livro_data['nome_livro'], "autor": livro_data['autor'], "ano": livro_data['ano']}
        for id_livro, livro_data in list(lib.items())[start:end]
    ]

    return {
        "page": page,
        "limite": limite,
        "total_livros": len(lib),
        "livros": sorted(livros_pag, key=lambda x: x["id"])
    }

#id
#nome
#autor
#ano
@app.post("/adicionar")
def post_livros(id_livro: int, livro: libros, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if id_livro in lib:
        raise HTTPException(status_code=400, detail="Este livro já existe")
    else:
        lib[id_livro] = livro.model_dump()
        return {"message": "O livro foi criado com sucesso"} 

#Dicionario = Hashmap
#Chave -> valor
@app.put("/atualizar/{id_livro}")
def put_livros(id_livro: int, livros: libros, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    livro = lib.get(id_livro)
    if not livro:
        raise HTTPException(status_code=400, detail="Livro não encontrado")
    else:
        #jogar a informação dentro do antigo dicionario(Lib) e não na referencia do antigo
        lib[id_livro] = livros.model_dump()

        return {"message": "As informações do livro foram atualizadas"}

@app.delete("/deletar/{id_livro}")
def delete_livro(id_livro: int, credentials: HTTPBasicCredentials = Depends(autenticar_usuario)):
    if id_livro not in lib:
        raise HTTPException(status_code=400, detail="Livro não encontrado")
    else:
        del lib[id_livro]

        return {"message": "Livro deletado com sucesso!"}