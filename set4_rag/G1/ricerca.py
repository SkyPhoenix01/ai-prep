"""S4G1 - Embeddings e database vettoriali.

OBIETTIVO
    Capire come funziona un database vettoriale "dentro", non solo come si usa:
    e' il pezzo su cui si regge ogni RAG (S4G2).

COSA STUDIARE (circa 1 ora)
    - Embedding: un vettore di numeri che rappresenta il significato di un testo.
      Testi simili -> vettori vicini. Lo stesso modello va usato per indicizzare e per cercare.
    - Distanze: coseno (direzione), prodotto scalare, euclidea (L2). Con vettori normalizzati
      coseno e prodotto scalare danno lo stesso ordine.
    - Ricerca esatta vs approssimata: confrontare la domanda con TUTTI i vettori e' esatto ma lento.
      I database usano indici ANN (Approximate Nearest Neighbor), il piu' diffuso e' HNSW:
      un grafo a piu' livelli che trova "quasi sempre" i vicini giusti, molto piu' in fretta.
      Il prezzo si misura con il RECALL: quanti dei veri k vicini l'indice restituisce.
    - Metadati e filtri: ogni vettore porta con se' dati (fonte, data, autore) per filtrare
      ("solo documenti del 2026") prima o durante la ricerca.
    - Le opzioni: Chroma (locale, semplice), pgvector (estensione di PostgreSQL: vettori accanto
      ai dati relazionali), Qdrant (server dedicato), Azure AI Search (servizio gestito, mondo .NET).

COSA FARE
    1. uv add chromadb
       Chroma calcola gli embedding con un modello locale gratuito (nessuna chiave API).
    2. Implementa similarita_coseno a mano (solo math, niente numpy): (a . b) / (|a| * |b|)
    3. Implementa IndiceSemantico: salvataggio su disco, metadati, filtro per metadato.
    4. Implementa cerca_esatta (forza bruta con similarita_coseno) e recall: confronta i risultati
       di Chroma (HNSW) con quelli esatti sugli stessi vettori.
    5. Nel blocco __main__ indicizza 20 frasi tue su argomenti diversi, con un metadato "tema",
       e prova ricerche con parole che NON compaiono nei testi, con e senza filtro.
    6. Scrivi set4_rag/G1/CONFRONTO.md: in 6-8 righe, quando sceglieresti Chroma, pgvector,
       Qdrant o Azure AI Search (pensa a un progetto .NET aziendale con SQL Server o PostgreSQL).
    7. Scrivi set4_rag/G1/test_ricerca.py per similarita_coseno (uguali -> 1, opposti -> -1,
       perpendicolari -> 0), cerca_esatta e recall, senza Chroma.
    8. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi; CONFRONTO.md presente.
"""
import math

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito


def similarita_coseno(a: list[float], b: list[float]) -> float:
    raise NotImplementedError


def cerca_esatta(domanda: list[float], vettori: dict[str, list[float]], k: int = 3) -> list[str]:
    """Ricerca per forza bruta: restituisce gli id dei k vettori piu' simili alla domanda."""
    raise NotImplementedError


def recall(trovati: list[str], esatti: list[str]) -> float:
    """Quota dei risultati esatti che compaiono anche tra quelli trovati (da 0 a 1)."""
    raise NotImplementedError


class IndiceSemantico:
    def __init__(self, cartella: str = "set4_rag/G1/indice", nome_collezione: str = "esercizio"):
        """Client Chroma persistente su disco (chromadb.PersistentClient(path=cartella)),
        collezione con distanza coseno: metadata={"hnsw:space": "cosine"}.
        Aggiungi la cartella dell'indice al .gitignore."""
        raise NotImplementedError

    def aggiungi(self, testi: list[str], metadati: list[dict]) -> None:
        """Aggiunge i testi con i loro metadati (es. {"tema": "auto"}); ogni testo ha un id univoco."""
        raise NotImplementedError

    def cerca(self, domanda: str, k: int = 3, filtro: dict | None = None) -> list[tuple[str, float]]:
        """Restituisce (testo, distanza) dei k piu' vicini; filtro es. {"tema": "cucina"} (parametro where)."""
        raise NotImplementedError


if __name__ == "__main__":
    TESTI = [
        ("Il gatto dorme sul divano tutto il pomeriggio.", {"tema": "animali"}),
        ("La mia macchina ha bisogno del tagliando.", {"tema": "auto"}),
        # TODO: arriva a 20 frasi su argomenti diversi
    ]
    indice = IndiceSemantico()
    indice.aggiungi([t for t, _ in TESTI], [m for _, m in TESTI])
    print(indice.cerca("devo portare l'auto dal meccanico"))
    print(indice.cerca("devo portare l'auto dal meccanico", filtro={"tema": "animali"}))
