"""S3G3 - Chatbot con memoria e streaming.

OBIETTIVO
    Capire che il modello NON ricorda nulla: la "memoria" e' la cronologia
    che rimandi tu a ogni chiamata. E mostrare la risposta mentre arriva.

COSA FARE
    1. Implementa la classe Chatbot:
       - self.cronologia: lista di messaggi {"role": "user"|"assistant", "content": str}
       - invia(testo): aggiunge il messaggio dell'utente, chiama il modello passando
         TUTTA la cronologia, aggiunge la risposta e la restituisce.
       - Usa lo streaming per stampare la risposta un pezzo alla volta.
    2. Gestisci gli errori: se la chiamata fallisce (rete, limite di richieste),
       riprova fino a 3 volte aspettando 1, 2, 4 secondi (backoff esponenziale),
       poi mostra un messaggio chiaro. Non lasciare la cronologia "sporca" se fallisce.
    3. Limita la cronologia: se supera MAX_MESSAGGI, togli i messaggi piu' vecchi.
       (Perche'? Ogni messaggio in piu' costa token e riempie la context window.)
    4. Loop da terminale nel blocco __main__: scrivi "esci" per terminare.
    5. Scrivi set3_ai/G3/test_chatbot.py: testa cronologia e taglio a MAX_MESSAGGI
       con una funzione finta al posto del modello (parametro `chiama_modello`).
    6. Cancella la riga DA_FARE = True.

STREAMING CON L'SDK DI ANTHROPIC
    with client.messages.stream(model=..., max_tokens=..., messages=...) as stream:
        for pezzo in stream.text_stream:
            print(pezzo, end="", flush=True)
    testo_completo = stream.get_final_message().content[0].text

CONTROLLO SERALE
    I tuoi test verdi senza API; retry e taglio della cronologia presenti.
"""
from typing import Callable

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"
MAX_MESSAGGI = 20


class Chatbot:
    def __init__(self, system_prompt: str = "Sei un assistente conciso.",
                 chiama_modello: Callable[[list[dict]], str] | None = None):
        """chiama_modello: funzione che riceve la cronologia e restituisce la risposta.
        Se None, usa il modello reale con streaming."""
        raise NotImplementedError

    def invia(self, testo: str) -> str:
        """Aggiunge il messaggio, ottiene la risposta, aggiorna la cronologia e la restituisce."""
        raise NotImplementedError


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    bot = Chatbot()
    while (testo := input("\nTu: ")).strip().lower() != "esci":
        print("Bot: ", end="")
        bot.invia(testo)
