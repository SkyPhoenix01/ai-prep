import pytest
from fastapi.testclient import TestClient
from app import app

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SPESE_DB", str(tmp_path / "test1.db"))
    return TestClient(app)

def test_crea(client):
    r = client.post("/spese", json={"descrizione": "Pizza", "importo": 100, "categoria": "cibo"})
    assert r.status_code == 201
    creata = r.json()
    assert "id" in creata and creata["descrizione"] == "Pizza" and creata["importo"] == 100 and creata["categoria"] == "cibo"

def test_lista(client):
    client.post("/spese", json={"descrizione": "Pizza", "importo": 100, "categoria": "cibo"})
    r = client.get("/spese")
    assert r.status_code == 200 and len(r.json()) == 1

def test_non_trovata(client):
    assert client.get("/spese/10000").status_code == 404
    assert client.delete("/spese/10000").status_code == 404