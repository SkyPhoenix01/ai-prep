"""S3G5 - Il ciclo dell'agente.

OBIETTIVO
    Un agente e' solo un ciclo: il modello ragiona, chiama uno strumento, osserva il risultato
    e ripete finche' non ha la risposta. Lo scrivi a mano per capire cosa fanno i framework.

IL CICLO
    messaggi = [domanda dell'utente]
    ripeti al massimo MAX_PASSI volte:
        risposta = modello(messaggi, tools)
        se risposta.stop_reason != "tool_use": restituisci il testo finale
        per ogni blocco tool_use: esegui il tool, aggiungi il tool_result ai messaggi
    se finisci i passi: restituisci un messaggio "non sono riuscito a concludere"

COSA FARE
    1. Riusa i tool di S3G4 (importa da ../G4/tools.py oppure copiali qui).
    2. Implementa la classe Agente con il ciclo descritto sopra.
       - MAX_PASSI evita cicli infiniti (e conti salati).
       - Il modello puo' chiedere piu' tool nella stessa risposta: eseguili tutti.
       - Logga OGNI passo in self.log: numero passo, tool, argomenti, risultato (troncato).
    3. Prova una domanda che richieda piu' passi, es.
       "Che differenza di temperatura c'e' tra Milano e Palermo? Dimmela in gradi."
    4. Scrivi set3_ai/G5/test_agente.py con un modello FINTO che prima chiede un tool
       e poi risponde: verifica che il tool venga eseguito, che il log abbia i passi giusti
       e che MAX_PASSI venga rispettato.
    5. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi; limite di passi e log presenti.
"""
from typing import Callable

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"
MAX_PASSI = 6


class Agente:
    def __init__(self, tools: list[dict], esegui_tool: Callable[[str, dict], str],
                 chiama_modello: Callable | None = None, max_passi: int = MAX_PASSI):
        """chiama_modello: funzione (messaggi, tools) -> risposta del modello.
        Se None usa il client Anthropic reale. Nei test passi una funzione finta."""
        self.log: list[dict] = []
        raise NotImplementedError

    def esegui(self, domanda: str) -> str:
        """Esegue il ciclo dell'agente e restituisce la risposta finale."""
        raise NotImplementedError


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    # from tools import TOOLS, esegui_tool   (dopo aver sistemato l'import)
    # agente = Agente(TOOLS, esegui_tool)
    # print(agente.esegui("Che differenza di temperatura c'e' tra Milano e Palermo?"))
    # for passo in agente.log: print(passo)
