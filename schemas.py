from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    preco: int

class ProdutoResponse(BaseModel):
    id: int
    nome: str
    preco: int

    class Config:
        from_attributes = True
