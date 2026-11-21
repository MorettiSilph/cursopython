#GET - POST - DELETE - PUT

# POST - Adicionar novos items (CREATE)
# GET - Buscar dados (Read)
# DELETE - Deletar informações (Delete)
# PUT - Atualizar informações (Update)

# CRUD

# Create
# Read
# Update
# Delete

from fastapi import FastAPI, HTTPException

app = FastAPI()

lib = {
    1: {"id": 1, "nome": "Ascenção", "autor": "Kaio Luiz", "ano": 1999},
}

@app.get("/meuslivros")
def get_livros():
    if not lib:
        return {"message": "não existe nenhum livro!"}
    else:
        return {"livros": lib}


#id
#nome
#autor
#ano
@app.post("/adicionar")
def post_livros(id_livro: int, nome_livro: str, autor: str, ano: int):
    if id_livro in lib:
        raise HTTPException(status_code=400, detail="Este livro já existe")
    else:
        lib[id_livro] = {"id": id_livro, "nome": nome_livro, "autor": autor, "ano": ano}
        return {"message": "O livro foi criado com sucesso"} 

@app.put("/atualizar/{id_livro}")
def put_livros(id_livro: int, nome_livro: str, autor: str, ano: int):
    livro = lib.get(id_livro)
    if not livro:
        raise HTTPException(status_code=400, detail="Livro não encontrado")
    else:
        if livro:
            livro["nome"] = nome_livro
        if autor:
            livro["autor"] = autor
        if ano:
            livro["ano"] = ano

        return {"message": "As informações do livro foram atualizadas"}

@app.delete("/deletar/{id_livro}")
def delete_livro(id_livro: int):
    if id_livro not in lib:
        raise HTTPException(status_code=400, detail="Livro não encontrado")
    else:
        del lib[id_livro]

        return {"message": "Livro deletado com sucesso!"}