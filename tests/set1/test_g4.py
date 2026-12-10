"""Settimana 1 - Giorno 4: ambienti, pacchetti, file e JSON.

Attesi:
- pyproject.toml nella radice della repo (creato con `uv init`)
- set1_python/G4/trasforma.py con:
    trasforma_file(percorso_input: str, percorso_output: str) -> None
  Legge un JSON che e' una lista di {"nome", "prezzo", "categoria"} e scrive un JSON
  {categoria: {"conteggio": int, "totale": float}} con il totale arrotondato a 2 decimali.
"""
import json
from pathlib import Path

import pytest

from conftest import ROOT, carica

FILE = "set1_python/G4/trasforma.py"


@pytest.fixture(scope="module")
def m():
    return carica(FILE)


def test_pyproject_presente(m):
    assert (ROOT / "pyproject.toml").exists(), "Manca pyproject.toml: esegui `uv init` nella radice della repo"


def test_trasforma_file(m, tmp_path):
    dati = [
        {"nome": "Mela", "prezzo": 0.5, "categoria": "frutta"},
        {"nome": "Pera", "prezzo": 0.7, "categoria": "frutta"},
        {"nome": "Latte", "prezzo": 1.29, "categoria": "latticini"},
    ]
    ingresso = tmp_path / "in.json"
    uscita = tmp_path / "out.json"
    ingresso.write_text(json.dumps(dati), encoding="utf-8")

    m.trasforma_file(str(ingresso), str(uscita))

    risultato = json.loads(Path(uscita).read_text(encoding="utf-8"))
    assert risultato == {
        "frutta": {"conteggio": 2, "totale": 1.2},
        "latticini": {"conteggio": 1, "totale": 1.29},
    }


def test_lista_vuota(m, tmp_path):
    ingresso = tmp_path / "in.json"
    uscita = tmp_path / "out.json"
    ingresso.write_text("[]", encoding="utf-8")
    m.trasforma_file(str(ingresso), str(uscita))
    assert json.loads(uscita.read_text(encoding="utf-8")) == {}
