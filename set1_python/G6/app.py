"""S1G6 (sabato) - Mini-progetto: API REST per le spese con FastAPI + SQLite.

OBIETTIVO
    Una piccola API completa: CRUD, validazione con Pydantic, database SQLite,
    documentazione Swagger automatica, test. FastAPI assomiglia molto alle
    Minimal API di ASP.NET: sfrutta il parallelo.

COSA FARE
    1. uv add fastapi uvicorn   (uvicorn e' il server web, come Kestrel)
    2. Implementa gli endpoint qui sotto.
    3. Avvia:  uv run uvicorn app:app --reload --app-dir set1_python/G6
       e apri http://127.0.0.1:8000/docs per provarla da Swagger.
    4. Scrivi ALMENO 2 TEST TUOI in un file set1_python/G6/test_app.py
       (usa fastapi.testclient.TestClient; guarda tests/set1/test_g6.py come esempio).
    5. Cancella la riga DA_FARE = True, commit e push.

ENDPOINT (percorsi e codici esattamente cosi')
    POST   /spese        body {"descrizione": str, "importo": float > 0, "categoria": str}
                         -> 201 + la spesa creata, compreso il campo "id"
    GET    /spese        -> 200 + lista di tutte le spese
    GET    /spese/{id}   -> 200 + la spesa, oppure 404 se non esiste
    DELETE /spese/{id}   -> 204 senza contenuto, oppure 404 se non esiste
    Dati non validi (importo <= 0, campi mancanti) -> 422: lo fa FastAPI da solo
    se il body e' un modello Pydantic con i vincoli giusti.

DATABASE
    - Usa il modulo standard sqlite3 (niente ORM per ora).
    - Il percorso del file .db va letto dalla variabile d'ambiente SPESE_DB
      con default "spese.db":  os.environ.get("SPESE_DB", "spese.db")
    - IMPORTANTE: leggi la variabile DENTRO la funzione che apre la connessione
      (a ogni richiesta), non una volta sola all'import: i test la cambiano
      per usare un database temporaneo.
    - Crea la tabella se non esiste: CREATE TABLE IF NOT EXISTS spese (...)
    - Usa sempre i parametri "?" nelle query (mai f-string: SQL injection!).

SUGGERIMENTI
    - status_code=201 nel decoratore:  @app.post("/spese", status_code=201)
    - 404:  raise HTTPException(status_code=404, detail="Spesa non trovata")
    - 204:  @app.delete("/spese/{spesa_id}", status_code=204) e restituisci Response(status_code=204)
    - conn.row_factory = sqlite3.Row ti permette di fare dict(riga).

COME VERIFICARE
    uv run pytest tests/set1/test_g6.py set1_python/G6
"""
import os
import sqlite3

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

app = FastAPI(title="API Spese")


class SpesaIn(BaseModel):
    """Il body di POST /spese. TODO: aggiungi i vincoli (importo > 0)."""
    descrizione: str
    importo: float
    categoria: str


def connessione() -> sqlite3.Connection:
    """Apre la connessione al database indicato da SPESE_DB e crea la tabella se manca."""
    raise NotImplementedError


@app.post("/spese", status_code=201)
def crea_spesa(spesa: SpesaIn) -> dict:
    raise NotImplementedError


@app.get("/spese")
def elenca_spese() -> list[dict]:
    raise NotImplementedError


@app.get("/spese/{spesa_id}")
def leggi_spesa(spesa_id: int) -> dict:
    raise NotImplementedError


@app.delete("/spese/{spesa_id}", status_code=204)
def elimina_spesa(spesa_id: int) -> Response:
    raise NotImplementedError
