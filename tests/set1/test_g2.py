"""Settimana 1 - Giorno 2: collezioni (l'equivalente di LINQ).

File atteso: set1_python/G2/vendite.py con due funzioni che danno lo stesso risultato:
- totali_per_categoria(percorso_csv: str) -> dict[str, float]               (con i cicli)
- totali_per_categoria_comprehension(percorso_csv: str) -> dict[str, float] (con comprehension)

Il CSV ha intestazione "data,categoria,importo"; gli importi vanno sommati e
arrotondati a 2 decimali. Usa il modulo standard csv.
"""
import pytest

from conftest import carica

FILE = "set1_python/G2/vendite.py"

CSV = """data,categoria,importo
2026-11-01,alimentari,12.50
2026-11-02,ristoranti,30.00
2026-11-03,alimentari,7.25
2026-11-04,trasporti,1.90
2026-11-05,ristoranti,45.10
2026-11-06,alimentari,0.10
"""

ATTESO = {"alimentari": 19.85, "ristoranti": 75.10, "trasporti": 1.90}


@pytest.fixture(scope="module")
def m():
    return carica(FILE)


@pytest.fixture
def file_csv(tmp_path):
    p = tmp_path / "vendite.csv"
    p.write_text(CSV, encoding="utf-8")
    return str(p)


def test_totali_con_cicli(m, file_csv):
    assert m.totali_per_categoria(file_csv) == ATTESO


def test_totali_con_comprehension(m, file_csv):
    assert m.totali_per_categoria_comprehension(file_csv) == ATTESO


def test_csv_solo_intestazione(m, tmp_path):
    p = tmp_path / "vuoto.csv"
    p.write_text("data,categoria,importo\n", encoding="utf-8")
    assert m.totali_per_categoria(str(p)) == {}
    assert m.totali_per_categoria_comprehension(str(p)) == {}
