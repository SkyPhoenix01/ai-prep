"""Settimana 1 - Giorno 3: classi, type hints, Pydantic.

File atteso: set1_python/G3/modelli.py con due modelli Pydantic (v2):
- Prodotto: nome (str, non vuoto), prezzo (float > 0), categoria (str)
- Ordine:   id (int), righe (list[RigaOrdine])
- RigaOrdine: prodotto (Prodotto), quantita (int >= 1)
e il metodo Ordine.totale() -> float (somma prezzo * quantita, arrotondata a 2 decimali).
"""
import pytest
from pydantic import ValidationError

from conftest import carica

FILE = "set1_python/G3/modelli.py"


@pytest.fixture(scope="module")
def m():
    return carica(FILE)


def test_prodotto_valido(m):
    p = m.Prodotto(nome="Caffe", prezzo=1.2, categoria="bar")
    assert p.nome == "Caffe" and p.prezzo == 1.2


@pytest.mark.parametrize("dati", [
    {"nome": "", "prezzo": 1.0, "categoria": "x"},        # nome vuoto
    {"nome": "Pane", "prezzo": 0, "categoria": "x"},      # prezzo non positivo
    {"nome": "Pane", "prezzo": -3, "categoria": "x"},
    {"nome": "Pane", "prezzo": "gratis", "categoria": "x"},
])
def test_prodotto_non_valido(m, dati):
    with pytest.raises(ValidationError):
        m.Prodotto(**dati)


def test_quantita_minima(m):
    p = m.Prodotto(nome="Pane", prezzo=2.0, categoria="alimentari")
    with pytest.raises(ValidationError):
        m.RigaOrdine(prodotto=p, quantita=0)


def test_totale_ordine(m):
    caffe = m.Prodotto(nome="Caffe", prezzo=1.2, categoria="bar")
    cornetto = m.Prodotto(nome="Cornetto", prezzo=1.35, categoria="bar")
    ordine = m.Ordine(id=1, righe=[
        m.RigaOrdine(prodotto=caffe, quantita=2),
        m.RigaOrdine(prodotto=cornetto, quantita=3),
    ])
    assert ordine.totale() == 6.45


def test_ordine_da_dizionario(m):
    ordine = m.Ordine.model_validate({
        "id": 7,
        "righe": [{"prodotto": {"nome": "Libro", "prezzo": 15.9, "categoria": "cultura"}, "quantita": 1}],
    })
    assert ordine.totale() == 15.9
