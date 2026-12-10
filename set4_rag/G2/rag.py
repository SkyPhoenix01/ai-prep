"""S4G2 - RAG completo: "chiedi ai tuoi documenti".

OBIETTIVO
    Far rispondere il modello usando i TUOI documenti, citando da dove prende le informazioni.
    RAG = Retrieval-Augmented Generation: prima recuperi i pezzi giusti, poi generi la risposta.

LE 4 FASI
    1. Caricamento: estrai il testo dai PDF (uv add pypdf).
    2. Chunking: dividi il testo in blocchi di ~800 caratteri con ~100 di sovrapposizione,
       ricordando per ogni blocco file e pagina di provenienza.
    3. Retrieval: indicizza i blocchi (Chroma, come in S4G1) e recupera i 4-5 piu' rilevanti.
    4. Generazione: manda al modello domanda + blocchi recuperati, chiedendo di rispondere
       SOLO con quelle informazioni e di citare le fonti come [file, pagina].
       Se l'informazione non c'e', deve dire "non lo trovo nei documenti".

COSA FARE
    1. Metti 3-5 PDF tuoi in set4_rag/G2/documenti/ (manuali, documentazione tecnica pubblica...).
       NON documenti aziendali riservati: questa repo e' pubblica!
       Aggiungi la cartella documenti/ al .gitignore se non vuoi pubblicarli.
    2. Implementa le funzioni qui sotto.
    3. Prova 5 domande, di cui almeno una la cui risposta NON e' nei documenti.
    4. Scrivi set4_rag/G2/test_rag.py per dividi_in_blocchi (dimensioni, sovrapposizione,
       metadati) e per costruisci_prompt, senza chiamare il modello.
    5. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi; la risposta cita le fonti; gestito il caso "non lo trovo".
"""
from dataclasses import dataclass

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"


@dataclass
class Blocco:
    testo: str
    file: str
    pagina: int


def carica_pdf(percorso: str) -> list[tuple[int, str]]:
    """Restituisce una lista di (numero_pagina, testo) per ogni pagina del PDF."""
    raise NotImplementedError


def dividi_in_blocchi(pagine: list[tuple[int, str]], file: str,
                      dimensione: int = 800, sovrapposizione: int = 100) -> list[Blocco]:
    raise NotImplementedError


def costruisci_prompt(domanda: str, blocchi: list[Blocco]) -> str:
    """Il prompt finale: istruzioni + blocchi numerati con la loro fonte + domanda."""
    raise NotImplementedError


def rispondi(domanda: str) -> str:
    """Recupera i blocchi rilevanti, costruisce il prompt, chiama il modello."""
    raise NotImplementedError


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    print(rispondi("TODO: una domanda sui tuoi documenti"))
