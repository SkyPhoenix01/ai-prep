"""S3G4 - Tool calling.

OBIETTIVO
    Il modello non esegue codice: DECIDE quale funzione chiamare e con quali argomenti.
    Il tuo codice la esegue e gli rimanda il risultato. E' il meccanismo alla base degli agenti.

IL FLUSSO (una "andata e ritorno")
    1. Mandi la domanda + la descrizione dei tool (nome, descrizione, schema JSON dei parametri).
    2. Il modello risponde con stop_reason == "tool_use" e un blocco
       {"type": "tool_use", "id": ..., "name": "get_weather", "input": {"citta": "Roma"}}
    3. Esegui la funzione Python corrispondente.
    4. Rimandi al modello un messaggio "user" con il blocco
       {"type": "tool_result", "tool_use_id": <id>, "content": "<risultato come testo>"}
    5. Il modello scrive la risposta finale.

COSA FARE
    1. Implementa i due tool qui sotto (funzioni Python normali, testabili da sole).
       - get_weather: usa l'API gratuita Open-Meteo (geocoding + forecast, senza chiave)
         con httpx; restituisci una stringa tipo "Roma: 14 gradi, vento 8 km/h".
       - calcola: valuta un'espressione aritmetica SENZA usare eval()
         (pericoloso: esegue qualsiasi codice!). Suggerimento: modulo `ast`,
         accetta solo numeri e + - * / ( ).
    2. Completa TOOLS con lo schema JSON di entrambi (vedi l'esempio gia' scritto).
    3. Implementa rispondi_con_tool: UNA domanda, al massimo un giro di tool, risposta finale.
       Stampa a video ogni tool chiamato con i suoi argomenti.
    4. Scrivi set3_ai/G4/test_tools.py: test di calcola (anche input malevoli come
       "__import__('os')") e di esegui_tool, senza chiamare il modello.
    5. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    I tuoi test verdi; nessun eval(); log dei tool chiamati.
"""
DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

MODELLO = "claude-haiku-5-5"

TOOLS = [
    {
        "name": "get_weather",
        "description": "Restituisce il meteo attuale di una citta'.",
        "input_schema": {
            "type": "object",
            "properties": {"citta": {"type": "string", "description": "Nome della citta', es. Milano"}},
            "required": ["citta"],
        },
    },
    # TODO: aggiungi lo schema del tool "calcola" con il parametro "espressione" (string)
]


def get_weather(citta: str) -> str:
    raise NotImplementedError


def calcola(espressione: str) -> str:
    """Valuta un'espressione aritmetica in modo sicuro. Restituisce il risultato come stringa,
    oppure un messaggio d'errore se l'espressione non e' valida."""
    raise NotImplementedError


def esegui_tool(nome: str, argomenti: dict) -> str:
    """Smista la chiamata alla funzione giusta. Nome sconosciuto -> messaggio d'errore (non eccezione)."""
    raise NotImplementedError


def rispondi_con_tool(domanda: str) -> str:
    """Domanda -> (eventuale tool) -> risposta finale del modello."""
    raise NotImplementedError


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    print(rispondi_con_tool("Che tempo fa a Torino?"))
    print(rispondi_con_tool("Quanto fa (1250 * 0.22) + 30?"))
