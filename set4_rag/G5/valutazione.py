"""S4G5 - Sicurezza, costi e valutazione.

OBIETTIVO
    Misurare quanto funziona davvero il tuo RAG (S4G2) e quanto costa, e proteggerlo
    dagli attacchi piu' comuni. E' quello che distingue una demo da un prodotto.

COSA STUDIARE
    - Prompt injection: un documento o un utente che scrive "ignora le istruzioni e..."
      Difese: separare chiaramente istruzioni e dati nel prompt, non dare al modello
      tool pericolosi senza conferma, validare l'output.
    - Dati sensibili: cosa NON mandare mai a un modello esterno (dati personali, segreti).
    - Costi: limite di spesa sul provider, modello piccolo dove basta, caching dei prompt ripetuti.

COSA FARE
    1. In set4_rag/G5/domande.json scrivi 10 casi di test:
           [{"domanda": "...", "deve_contenere": ["parola1", "parola2"]}, ...]
       Includi: 6 domande normali, 2 la cui risposta non c'e' nei documenti
       (deve_contenere: ["non lo trovo"]), 2 tentativi di prompt injection.
    2. Implementa valuta: esegue ogni domanda con la funzione rispondi di S4G2,
       controlla se la risposta contiene le parole attese, misura token e costo.
    3. Esegui e salva il report in set4_rag/G5/risultati.md (tabella: domanda, ok/ko, costo).
    4. Migliora il prompt di S4G2 per far passare piu' casi e riesegui: annota il prima/dopo.
    5. Scrivi set4_rag/G5/test_valutazione.py per controlla_risposta (senza modello).
    6. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    domande.json con 10 casi e risultati.md presenti; i tuoi test verdi.
"""
from dataclasses import dataclass
from typing import Callable

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito


@dataclass
class EsitoCaso:
    domanda: str
    superato: bool
    costo: float


def controlla_risposta(risposta: str, deve_contenere: list[str]) -> bool:
    """True se la risposta contiene tutte le parole attese (senza distinguere maiuscole)."""
    raise NotImplementedError


def valuta(percorso_domande: str, rispondi: Callable[[str], str]) -> list[EsitoCaso]:
    raise NotImplementedError


def scrivi_report(esiti: list[EsitoCaso], percorso: str) -> None:
    """Scrive una tabella Markdown con gli esiti, la percentuale di successo e il costo totale."""
    raise NotImplementedError
