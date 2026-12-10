"""S3G1 - Come funzionano gli LLM (in pratica) + prima chiamata all'API.

OBIETTIVO
    Fare la prima chiamata a un modello e capire token, context window, temperature e costi.

COSA STUDIARE
    - Token: il modello legge e scrive "pezzi di parola"; si paga per token in ingresso e in uscita.
    - Context window: quanti token il modello puo' considerare in una richiesta.
    - temperature: 0 = risposte piu' prevedibili, valori alti = piu' varie.
    - Allucinazioni: il modello puo' inventare con sicurezza. Non e' un database.

PREPARAZIONE
    1. uv add anthropic python-dotenv
    2. Crea un file .env nella RADICE della repo (e' gia' escluso da .gitignore!):
           ANTHROPIC_API_KEY=la-tua-chiave
       Mai scrivere la chiave nel codice o farne commit.
    3. Controlla i prezzi attuali per milione di token del modello che usi
       sulla pagina dei prezzi del provider e mettili nelle costanti qui sotto.

COSA FARE
    1. Implementa calcola_costo (pura matematica: testabile senza rete).
    2. Implementa chiedi: una chiamata al modello che restituisce testo e token usati.
    3. Nel blocco __main__ fai 3 domande con temperature diverse e confronta risposte e costi.
    4. Scrivi in set3_ai/G1/test_chiamata.py almeno 2 test di calcola_costo.
    5. Cancella la riga DA_FARE = True.

COME SI CHIAMA L'API (SDK Python di Anthropic)
    client = anthropic.Anthropic()          # legge ANTHROPIC_API_KEY dall'ambiente
    risposta = client.messages.create(
        model=MODELLO,
        max_tokens=500,
        temperature=0.7,
        messages=[{"role": "user", "content": "Ciao!"}],
    )
    risposta.content[0].text       -> il testo
    risposta.usage.input_tokens    -> token in ingresso
    risposta.usage.output_tokens   -> token in uscita

CONTROLLO SERALE
    I tuoi test verdi (non chiamano l'API), nessuna chiave nel codice.
"""
from dataclasses import dataclass

import anthropic
from dotenv import load_dotenv

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"  # un modello piccolo ed economico va benissimo per esercitarsi
PREZZO_INPUT_PER_MILIONE = 0.0   # TODO: euro/dollari per 1 milione di token in ingresso
PREZZO_OUTPUT_PER_MILIONE = 0.0  # TODO: per 1 milione di token in uscita


@dataclass
class Risposta:
    testo: str
    token_input: int
    token_output: int


def calcola_costo(token_input: int, token_output: int,
                  prezzo_input_per_milione: float, prezzo_output_per_milione: float) -> float:
    """Costo di una chiamata. Esempio: 1.000 token in ingresso a 1,0 per milione
    + 500 in uscita a 5,0 per milione = 0,001 + 0,0025 = 0,0035."""
    raise NotImplementedError


def chiedi(domanda: str, temperature: float = 0.7) -> Risposta:
    """Manda la domanda al modello e restituisce testo e token usati."""
    raise NotImplementedError


if __name__ == "__main__":
    load_dotenv()  # carica ANTHROPIC_API_KEY dal file .env
    for t in (0.0, 0.7, 1.0):
        r = chiedi("Spiega in due frasi cos'e' la dependency injection.", temperature=t)
        costo = calcola_costo(r.token_input, r.token_output,
                              PREZZO_INPUT_PER_MILIONE, PREZZO_OUTPUT_PER_MILIONE)
        print(f"--- temperature={t}  token={r.token_input}+{r.token_output}  costo={costo:.6f}")
        print(r.testo)
