"""S1G4 - Ambienti, pacchetti, moduli, file e JSON.

OBIETTIVO
    Capire come si organizza un progetto Python moderno e leggere/scrivere JSON.

COSA FARE
    1. Nella RADICE della repo esegui `uv init` (se non l'hai gia' fatto):
       crea pyproject.toml, che e' l'equivalente del .csproj (nome, versione, dipendenze).
       Poi aggiungi le dipendenze usate finora:
           uv add pydantic httpx fastapi
           uv add --dev pytest
       Da quel momento i test si lanciano semplicemente con: uv run pytest
    2. Studia: import di moduli, file .env con python-dotenv (uv add python-dotenv),
       os.environ per le variabili d'ambiente.
    3. Implementa trasforma_file qui sotto.
    4. Cancella la riga DA_FARE = True.

COSA FA trasforma_file
    Input: un file JSON che contiene una LISTA di prodotti
        [
          {"nome": "Mela",  "prezzo": 0.5,  "categoria": "frutta"},
          {"nome": "Pera",  "prezzo": 0.7,  "categoria": "frutta"},
          {"nome": "Latte", "prezzo": 1.29, "categoria": "latticini"}
        ]
    Output: un file JSON con un riepilogo per categoria
        {
          "frutta":    {"conteggio": 2, "totale": 1.2},
          "latticini": {"conteggio": 1, "totale": 1.29}
        }
    - "totale" arrotondato a 2 decimali.
    - Lista vuota in ingresso -> {} in uscita.

SUGGERIMENTI
    - json.load(f) legge da un file aperto, json.dump(dati, f, indent=2) scrive.
      (json.loads / json.dumps lavorano invece su stringhe.)
    - Apri sempre i file con encoding="utf-8".
    - dict.setdefault(chiave, valore_iniziale) e' comodo per i contatori.

COME VERIFICARE
    uv run pytest tests/set1/test_g4.py
"""
import json
import modelli

def trasforma_file(percorso_input: str, percorso_output: str) -> None:
    """Legge la lista di prodotti da percorso_input e scrive il riepilogo per categoria
    in percorso_output. Non restituisce nulla."""

    riepilogo: dict[str, modelli.RiepilogoCat] = {}

    with open(percorso_input, 'r') as f:
        prodotti: list[modelli.Prodotto] = json.load(f)
        for p in prodotti:
            voce: [str, modelli.RiepilogoCat] = riepilogo.setdefault(p["categoria"], {"conteggio": 0, "totale": 0.0})
            voce["conteggio"] += 1
            voce["totale"] += p["prezzo"]
        for voce in riepilogo.values():
            voce["totale"] = round(voce["totale"], 2)
        
    with open(percorso_output, 'w') as f:
        json.dump(riepilogo, f, indent=2)

if __name__ == "__main__":
    # Crea a mano un prodotti.json in questa cartella per provare.
    trasforma_file("set1_python/G4/prodotti.json", "set1_python/G4/riepilogo.json")
    print(open("set1_python/G4/riepilogo.json", encoding="utf-8").read())
