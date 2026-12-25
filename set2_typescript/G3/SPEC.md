# Schermate
## Spese
elenco di spese restituito da api con campi('id', 'descrizione', 'importo', 'categoria'). L'elenco raffigura una lista di scontrini dove si vedono i dettagli. Per rimuovere una spesa all'hover apparira un pulsante '-' che al click si trasforma in 'x' per avere conferma dell'eliminazione. Per l'aggiunta deve apparire un form al click di un pulsante dove inserire ('descrizione', 'importo', 'categoria')

# Chiamate Api
l'api risponde all'indirizzo http://127.0.0.1:8000 e gli endpoint sono 
- POST /spese -> aggiunta spesa
- GET /spese -> lista spese
- GET /spese/{id} -> dettaglio spesa singola
- DELETE /spese/{id} -> delete spesa

# NON FARE
- pagina login
- grafica elaborata