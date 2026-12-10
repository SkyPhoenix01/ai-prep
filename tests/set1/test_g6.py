"""Settimana 1 - Giorno 6 (sabato): API REST per le spese con FastAPI + SQLite.

File atteso: set1_python/G6/app.py che espone l'oggetto `app` (FastAPI).
Il percorso del database SQLite si legge dalla variabile d'ambiente SPESE_DB
(default a tua scelta, es. "spese.db"), letta quando arriva la richiesta
(non solo all'import), cosi' i test usano un database temporaneo.

Endpoint:
- POST   /spese        body {"descrizione": str, "importo": float > 0, "categoria": str}
                       -> 201 con la spesa creata, che include "id"
- GET    /spese        -> 200 con la lista delle spese
- GET    /spese/{id}   -> 200 con la spesa, 404 se non esiste
- DELETE /spese/{id}   -> 204, 404 se non esiste
Dati non validi (importo <= 0, campi mancanti) -> 422 (lo fa Pydantic da solo).

In piu' devi scrivere tu almeno 2 test tuoi in set1_python/G6/test_*.py.
"""
import pytest
from fastapi.testclient import TestClient

from conftest import ROOT, carica, da_fare

FILE = "set1_python/G6/app.py"


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SPESE_DB", str(tmp_path / "test.db"))
    m = carica(FILE)
    with TestClient(m.app) as c:
        yield c


SPESA = {"descrizione": "Pizza", "importo": 12.5, "categoria": "ristoranti"}


def test_crea_e_leggi(client):
    r = client.post("/spese", json=SPESA)
    assert r.status_code == 201
    creata = r.json()
    assert "id" in creata and creata["descrizione"] == "Pizza"

    r = client.get(f"/spese/{creata['id']}")
    assert r.status_code == 200 and r.json()["importo"] == 12.5


def test_lista(client):
    client.post("/spese", json=SPESA)
    client.post("/spese", json={**SPESA, "descrizione": "Treno", "categoria": "trasporti"})
    r = client.get("/spese")
    assert r.status_code == 200 and len(r.json()) == 2


def test_non_trovata(client):
    assert client.get("/spese/9999").status_code == 404
    assert client.delete("/spese/9999").status_code == 404


def test_elimina(client):
    spesa_id = client.post("/spese", json=SPESA).json()["id"]
    assert client.delete(f"/spese/{spesa_id}").status_code == 204
    assert client.get(f"/spese/{spesa_id}").status_code == 404


@pytest.mark.parametrize("dati", [
    {**SPESA, "importo": 0},
    {**SPESA, "importo": -5},
    {"descrizione": "Senza importo", "categoria": "x"},
])
def test_dati_non_validi(client, dati):
    assert client.post("/spese", json=dati).status_code == 422


def test_hai_scritto_test_tuoi():
    cartella = ROOT / "set1_python/G6"
    app = cartella / "app.py"
    if not app.exists() or da_fare(app):
        pytest.skip("Esercizio non ancora fatto")
    tuoi = list(cartella.glob("test_*.py"))
    assert tuoi, "Aggiungi almeno 2 test tuoi in set1_python/G6/test_*.py"
