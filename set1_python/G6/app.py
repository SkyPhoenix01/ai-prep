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
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API Spese")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001", "http://127.0.0.1:3001"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Content-Type"],
)
class SpesaIn(BaseModel):
    """Il body di POST /spese. TODO: aggiungi i vincoli (importo > 0)."""
    descrizione: str
    importo: float = Field(gt=0)
    categoria: str

def exist(cur, id: int) -> bool:
    cur.execute("SELECT EXISTS(SELECT 1 FROM spese WHERE id = ?)", (id,))
    exists = cur.fetchone()[0]
    return bool(exists)

def connessione() -> sqlite3.Connection:
    """Apre la connessione al database indicato da SPESE_DB e crea la tabella se manca."""
    SPESE_DB = os.environ.get("SPESE_DB", "spese.db")
    conn = sqlite3.connect(SPESE_DB)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS spese(id INTEGER PRIMARY KEY, descrizione TEXT NOT NULL, importo REAL NOT NULL, categoria TEXT NOT NULL)")
    conn.commit()
    return cur

@app.post("/spese", status_code=201)
def crea_spesa(spesa: SpesaIn) -> dict:
    cur = connessione()
    cur.execute("INSERT INTO spese(descrizione, importo, categoria) VALUES (?, ?, ?)", (spesa.descrizione, spesa.importo, spesa.categoria))
    cur.connection.commit()
    return {"id": cur.lastrowid, **spesa.model_dump()}


@app.get("/spese")
def elenca_spese() -> list[dict]:
    cur = connessione()
    cur.execute("SELECT * FROM spese")
    return [dict(riga) for riga in cur.fetchall()]

@app.get("/spese/{spesa_id}")
def leggi_spesa(spesa_id: int) -> dict:
    cur = connessione()
    if (not exist(cur, spesa_id)): raise HTTPException(status_code=404, detail="Spesa non trovata")
    res = cur.execute("SELECT * FROM spese WHERE id = ?", (spesa_id,))
    return dict(res.fetchone())

@app.delete("/spese/{spesa_id}", status_code=204)
def elimina_spesa(spesa_id: int) -> Response:
    cur = connessione()
    if (not exist(cur, spesa_id)): raise HTTPException(status_code=404, detail="Spesa non trovata")
    cur.execute("DELETE FROM spese WHERE id = ?", (spesa_id,))
    cur.connection.commit()
    return Response(status_code=204)

