"""S4G1 - Embeddings e ricerca semantica.

OBIETTIVO
    Cercare per SIGNIFICATO e non per parola chiave: "auto" deve trovare anche "macchina".

COSA STUDIARE
    - Embedding: un vettore di numeri che rappresenta il significato di un testo.
      Testi simili -> vettori vicini.
    - Similarita' coseno: misura quanto due vettori "puntano nella stessa direzione" (da -1 a 1).
    - Database vettoriale: salva gli embedding e trova i piu' vicini. Qui usi Chroma in locale.

COSA FARE
    1. Implementa similarita_coseno a mano (solo math, niente numpy): ti serve per capire.
       Formula: (a . b) / (|a| * |b|)
    2. uv add chromadb
       Chroma calcola da solo gli embedding con un modello locale gratuito (nessuna chiave API).
    3. Implementa IndiceSemantico: aggiungi(testi) e cerca(domanda, k).
    4. Nel blocco __main__ indicizza i 20 testi di esempio (scrivili tu: frasi su argomenti
       diversi) e prova ricerche con parole che NON compaiono nei testi.
    5. Scrivi set4_rag/G1/test_ricerca.py per similarita_coseno
       (vettori uguali -> 1, opposti -> -1, perpendicolari -> 0).
    6. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi.
"""
import math

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito


def similarita_coseno(a: list[float], b: list[float]) -> float:
    raise NotImplementedError


class IndiceSemantico:
    def __init__(self, nome_collezione: str = "esercizio"):
        """Crea un client Chroma in memoria (chromadb.Client()) e una collezione."""
        raise NotImplementedError

    def aggiungi(self, testi: list[str]) -> None:
        """Aggiunge i testi alla collezione (ogni testo ha bisogno di un id univoco)."""
        raise NotImplementedError

    def cerca(self, domanda: str, k: int = 3) -> list[str]:
        """Restituisce i k testi piu' vicini per significato alla domanda."""
        raise NotImplementedError


if __name__ == "__main__":
    TESTI = [
        "Il gatto dorme sul divano tutto il pomeriggio.",
        "La mia macchina ha bisogno del tagliando.",
        # TODO: arriva a 20 frasi su argomenti diversi
    ]
    indice = IndiceSemantico()
    indice.aggiungi(TESTI)
    print(indice.cerca("devo portare l'auto dal meccanico"))
