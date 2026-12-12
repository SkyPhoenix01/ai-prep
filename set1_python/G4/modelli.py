from pydantic import BaseModel, Field

class Prodotto(BaseModel):
    nome: str
    prezzo: float
    categoria: str

class RiepilogoCat(BaseModel):
    conteggio: int
    totale: float