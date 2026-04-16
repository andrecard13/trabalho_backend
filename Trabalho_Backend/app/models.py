def filme_serializer(filme) -> dict:
    return {
        "id": str(filme["_id"]),
        "titulo": filme["titulo"],
        "diretor": filme["diretor"],
        "ano": filme["ano"],
        "genero": filme["genero"],
    }