"""S1G2 - Collezioni: list, dict, set, tuple e comprehension (l'equivalente di LINQ).

OBIETTIVO
    Leggere un CSV di vendite e calcolare il totale per categoria in due modi:
    prima con i cicli "classici", poi con le comprehension.

FORMATO DEL CSV (con intestazione)
    data,categoria,importo
    2026-11-01,alimentari,12.50
    2026-11-02,ristoranti,30.00
    ...

COSA FARE
    1. Studia list, dict, set, tuple e le comprehension:
           [x * 2 for x in numeri if x > 0]       ~ numeri.Where(x => x > 0).Select(x => x * 2)
           {k: v for k, v in coppie}              ~ ToDictionary(...)
           sum(x.importo for x in righe)          ~ righe.Sum(x => x.Importo)
    2. Implementa le due funzioni qui sotto (stesse firme, stesso risultato).
    3. Crea un tuo file vendite.csv di prova in questa cartella e provale con il blocco __main__.
    4. Cancella la riga DA_FARE = True.

REGOLE SUL RISULTATO
    - Restituisce dict[str, float]: {"alimentari": 19.85, "ristoranti": 75.1, ...}
    - Ogni totale arrotondato a 2 decimali con round(..., 2).
    - CSV con la sola intestazione -> {} (dizionario vuoto).

SUGGERIMENTI
    - Usa il modulo standard `csv`: csv.DictReader restituisce ogni riga come dict
      {"data": "...", "categoria": "...", "importo": "12.50"} (tutto stringa! converti con float()).
    - Apri il file con: with open(percorso_csv, encoding="utf-8") as f:
      (`with` e' come `using` in C#: chiude il file da solo).
    - dict.get(chiave, 0) restituisce 0 se la chiave non c'e' (come GetValueOrDefault).

COME VERIFICARE
    uv run --with pytest pytest tests/set1/test_g2.py
"""
import csv

def totali_per_categoria(percorso_csv: str) -> dict[str, float]:
    """Versione con i cicli for: scorri le righe e accumula i totali in un dizionario."""

    ris: dict[str, float] = {}
    with open(percorso_csv, newline="", encoding="utf-8") as f:
        for riga in csv.DictReader(f):
            if riga["categoria"] in ris:
                ris[str(riga["categoria"])] += float(riga["importo"])
            else:
                ris[str(riga["categoria"])] = float(riga["importo"])
    return ris


def totali_per_categoria_comprehension(percorso_csv: str) -> dict[str, float]:
    """Stessa cosa, ma usando comprehension (niente append o += in un ciclo esplicito).

    Idea: prima ricava l'insieme delle categorie con una set comprehension,
    poi costruisci il dizionario con una dict comprehension che per ogni
    categoria somma gli importi delle righe di quella categoria.
    """
    ris: dict[str, float] = {}

    with open(percorso_csv, newline="", encoding="utf-8") as f:
        file = list(csv.DictReader(f))
        categorie = {i["categoria"] for i in file}
        ris = {c: sum([float(x["importo"]) for x in file if x["categoria"] == c]) for c in categorie}

    return ris
    


if __name__ == "__main__":
    print(totali_per_categoria("set1_python/G2/vendite.csv"))
    print(totali_per_categoria_comprehension("set1_python/G2/vendite.csv"))
