"""Settimana 1 - Giorno 1: sintassi di base.

File atteso: set1_python/G1/esercizi.py con tre funzioni:
- fizzbuzz(n: int) -> list[str]
- calcola_iva(imponibile: float, aliquota: float = 22) -> float  (IVA arrotondata a 2 decimali)
- parse_data(testo: str) -> datetime.date  (formato "gg/mm/aaaa", ValueError se non valida)
"""
import datetime

import pytest

from conftest import carica

FILE = "set1_python/G1/esercizi.py"


@pytest.fixture(scope="module")
def m():
    return carica(FILE)


def test_fizzbuzz_primi_15(m):
    atteso = ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
              "11", "Fizz", "13", "14", "FizzBuzz"]
    assert m.fizzbuzz(15) == atteso


def test_fizzbuzz_zero(m):
    assert m.fizzbuzz(0) == []


def test_iva_default_22(m):
    assert m.calcola_iva(100) == 22.0


def test_iva_aliquota_ridotta(m):
    assert m.calcola_iva(100, 10) == 10.0


def test_iva_arrotondata(m):
    assert m.calcola_iva(19.99) == 4.4


def test_parse_data_valida(m):
    assert m.parse_data("25/12/2026") == datetime.date(2026, 12, 25)


@pytest.mark.parametrize("testo", ["31/02/2026", "2026-12-25", "ciao", ""])
def test_parse_data_non_valida(m, testo):
    with pytest.raises(ValueError):
        m.parse_data(testo)
