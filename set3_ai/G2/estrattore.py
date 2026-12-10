"""S3G2 - Prompt e output strutturati.

OBIETTIVO
    Far restituire al modello dati strutturati e validati, non testo libero:
    e' la base di ogni integrazione seria (il resto del tuo codice si aspetta tipi certi).

COSA STUDIARE
    - System prompt: le istruzioni fisse ("sei un assistente che...").
    - Few-shot: 1-3 esempi di input/output dentro il prompt migliorano molto la precisione.
    - Output JSON validato con Pydantic: se il modello sbaglia formato, te ne accorgi subito.

COSA FARE
    1. Implementa estrai_richiesta: riceve il testo di un'email di un cliente e restituisce
       un oggetto RichiestaCliente.
    2. Il prompt deve chiedere SOLO JSON con i campi del modello. Valida la risposta con
       RichiestaCliente.model_validate_json(testo).
    3. Se la validazione fallisce, riprova UNA volta mandando al modello anche l'errore.
    4. Prova con le 3 email del blocco __main__ e inventane altre 2 difficili
       (email ambigua, email in inglese, email senza nome del cliente).
    5. Scrivi set3_ai/G2/test_estrattore.py: testa la validazione con JSON scritti a mano
       (giusti e sbagliati) e la logica di "riprova" con una funzione finta al posto del modello.
       Suggerimento: fai in modo che estrai_richiesta accetti un parametro opzionale
       `chiama_modello` (una funzione prompt -> testo) da sostituire nei test.
    6. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi senza chiamare l'API; gestione dell'errore di validazione presente.
"""
from typing import Callable, Literal

from pydantic import BaseModel

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"


class RichiestaCliente(BaseModel):
    cliente: str | None          # nome del cliente, None se non c'e'
    richiesta: str               # riassunto in una frase
    urgenza: Literal["bassa", "media", "alta"]


SYSTEM_PROMPT = """TODO: scrivi qui le istruzioni.
Spiega i campi, i valori ammessi per urgenza, e chiedi SOLO JSON valido senza altro testo.
Aggiungi uno o due esempi (few-shot)."""


def chiama_claude(prompt: str) -> str:
    """Chiamata reale al modello (system prompt + prompt utente) che restituisce il testo."""
    raise NotImplementedError


def estrai_richiesta(email: str,
                     chiama_modello: Callable[[str], str] = chiama_claude) -> RichiestaCliente:
    """Estrae cliente, richiesta e urgenza dal testo dell'email. Riprova una volta se il JSON non e' valido."""
    raise NotImplementedError


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    EMAIL = [
        "Buongiorno, sono Marco Bianchi. Il gestionale non stampa piu' le fatture da stamattina e domani "
        "abbiamo la chiusura del mese. Potete aiutarci subito?",
        "Ciao, quando avete tempo mi mandate il listino aggiornato? Grazie, Giulia",
        "Volevo sapere se e' possibile aggiungere un utente alla nostra licenza.",
    ]
    for e in EMAIL:
        print(estrai_richiesta(e))
