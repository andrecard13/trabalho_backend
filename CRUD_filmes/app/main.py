from fastapi import FastAPI
from bson import ObjectId
from app.database import collection
from app.schemas import Filme
from app.models import filme_serializer

app = FastAPI()


@app.post("/filmes")
def criar_filme(filme: Filme):
    result = collection.insert_one(filme.dict())
    return {"id": str(result.inserted_id)}


@app.get("/filmes")
def listar_filmes():
    filmes = collection.find()
    return [filme_serializer(f) for f in filmes]


@app.get("/filmes/{id}")
def buscar_filme(id: str):
    filme = collection.find_one({"_id": ObjectId(id)})
    if filme:
        return filme_serializer(filme)
    return {"erro": "Filme não encontrado"}


@app.put("/filmes/{id}")
def atualizar_filme(id: str, filme: Filme):
    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": filme.dict()}
    )
    return {"msg": "Filme atualizado"}


@app.delete("/filmes/{id}")
def deletar_filme(id: str):
    collection.delete_one({"_id": ObjectId(id)})
    return {"msg": "Filme removido"}