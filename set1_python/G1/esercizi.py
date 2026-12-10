"""S1G1 - Sintassi di base di Python.

OBIETTIVO
    Prendere confidenza con la sintassi: variabili, if/for/while, funzioni, f-string.
    In Python i blocchi si definiscono con l'indentazione (4 spazi), non con le graffe.

COSA FARE
    Implementa le tre funzioni qui sotto. Le firme (nomi e parametri) NON vanno cambiate:
    i test automatici le chiamano esattamente cosi'.

    Quando hai finito, CANCELLA la riga `DA_FARE = True` qui sotto: finche' c'e',
    i test di questo file vengono saltati.

COME VERIFICARE
    Dalla radice della repo:
        uv run --with pytest pytest tests/set1/test_g1.py
    oppure prova a mano eseguendo questo file:
        uv run python set1_python/G1/esercizi.py

PARALLELI CON C#
    - Nessun tipo obbligatorio, ma i "type hints" (es. `n: int`) aiutano editor e lettori.
    - `range(1, n + 1)` e' come `Enumerable.Range(1, n)`.
    - f-string: f"Totale: {totale}" e' come $"Totale: {totale}".
"""
import datetime

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito


def fizzbuzz(n: int) -> list[str]:
    """Restituisce la lista dei numeri da 1 a n come stringhe, con queste sostituzioni:
    - multipli di 3 -> "Fizz"
    - multipli di 5 -> "Buzz"
    - multipli di 3 e di 5 -> "FizzBuzz"

    Esempio: fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    Se n e' 0 restituisce una lista vuota.

    Suggerimento: parti da `risultato = []` e usa `risultato.append(...)`.
    """
    raise NotImplementedError


def calcola_iva(imponibile: float, aliquota: float = 22) -> float:
    """Restituisce l'IVA (non il totale!) arrotondata a 2 decimali.

    Esempi:
        calcola_iva(100)      -> 22.0
        calcola_iva(100, 10)  -> 10.0
        calcola_iva(19.99)    -> 4.4

    Suggerimento: la funzione built-in round(valore, 2).
    `aliquota: float = 22` e' un parametro con valore di default, come in C#.
    """
    raise NotImplementedError


def parse_data(testo: str) -> datetime.date:
    """Converte una stringa "gg/mm/aaaa" in un oggetto datetime.date.

    Esempio: parse_data("25/12/2026") -> datetime.date(2026, 12, 25)

    Se la stringa non e' valida (formato sbagliato, data inesistente come 31/02,
    stringa vuota) deve sollevare ValueError.

    Suggerimento: datetime.datetime.strptime(testo, "%d/%m/%Y").date()
    e' l'equivalente di DateTime.ParseExact. Solleva gia' ValueError da sola.
    """
    raise NotImplementedError


# Questo blocco gira solo se esegui il file direttamente (come un Main di prova).
if __name__ == "__main__":
    print(fizzbuzz(15))
    print(calcola_iva(100))
    print(parse_data("25/12/2026"))
