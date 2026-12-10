"""S1G3 - Classi, type hints e Pydantic (l'equivalente dei DTO con validazione).

OBIETTIVO
    Modellare prodotti e ordini con Pydantic v2: i dati sbagliati devono essere
    rifiutati automaticamente con un errore di validazione.

COSA FARE
    1. Studia: class, __init__, self, @dataclass, type hints (list[str], str | None).
    2. Installa Pydantic se non c'e': uv add pydantic
    3. Definisci le tre classi qui sotto ereditando da BaseModel.
    4. Cancella la riga DA_FARE = True.

LE CLASSI (nomi e campi esattamente cosi')
    Prodotto
        nome: str       -> non puo' essere vuoto
        prezzo: float   -> deve essere > 0
        categoria: str
    RigaOrdine
        prodotto: Prodotto
        quantita: int   -> deve essere >= 1
    Ordine
        id: int
        righe: list[RigaOrdine]
        metodo totale(self) -> float: somma di prezzo * quantita, arrotondata a 2 decimali

SUGGERIMENTI
    - Vincoli con Field:  nome: str = Field(min_length=1)
                          prezzo: float = Field(gt=0)      # gt = greater than
                          quantita: int = Field(ge=1)      # ge = greater or equal
    - Creare da un dizionario (es. JSON):  Ordine.model_validate({...})
    - Convertire in dizionario:            ordine.model_dump()
    - Un dato non valido solleva pydantic.ValidationError (come una validazione
      con DataAnnotations, ma automatica alla creazione dell'oggetto).

COME VERIFICARE
    uv run --with pytest --with pydantic pytest tests/set1/test_g3.py
"""
from pydantic import BaseModel, Field

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito


class Prodotto(BaseModel):
    # TODO: campi nome, prezzo, categoria con i vincoli descritti sopra
    pass


class RigaOrdine(BaseModel):
    # TODO: campi prodotto e quantita
    pass


class Ordine(BaseModel):
    # TODO: campi id e righe

    def totale(self) -> float:
        """Somma di prezzo * quantita di tutte le righe, arrotondata a 2 decimali."""
        raise NotImplementedError


if __name__ == "__main__":
    caffe = Prodotto(nome="Caffe", prezzo=1.2, categoria="bar")
    ordine = Ordine(id=1, righe=[RigaOrdine(prodotto=caffe, quantita=2)])
    print(ordine.totale())  # 2.4
    # Prova anche un dato sbagliato e guarda l'errore:
    # Prodotto(nome="", prezzo=-1, categoria="x")
