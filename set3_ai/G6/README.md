# S3G6 (sabato) — Mini-progetto: assistente con tool reali

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Un agente che lavora sui **tuoi** dati: le spese dell'API di S1G6, interrogate tramite tool.

## Cosa fare
1. **`assistente.py`**: un agente (riusa la classe di S3G5) con questi tool:
   - `elenca_spese(categoria: str | None, da: str | None, a: str | None)`: legge dal database SQLite di S1G6
   - `totale_spese(categoria: str | None, mese: str | None)`: es. mese `"2026-11"`
   - `aggiungi_spesa(descrizione, importo, categoria)`: scrive (chiedi conferma all'utente prima di eseguire!)
2. **`domande.md`**: 5 domande di prova con la risposta attesa, ad esempio:
   - "Quanto ho speso in ristoranti a novembre?"
   - "Qual è la categoria su cui spendo di più?"
   - "Aggiungi 12 euro di pizza in ristoranti."
3. Esegui le 5 domande e salva l'output, con il log dei tool, in **`esecuzione.log`**.
4. **`assistente_framework.py`**: rifai lo stesso con un framework (LangGraph oppure l'SDK degli agenti del provider). In **`confronto.md`** scrivi 5 righe: cosa ti semplifica, cosa ti nasconde, quale useresti in produzione.
5. Test con modello finto per i tool in `test_assistente.py`.

## Fatto quando
Risponde correttamente alle 5 domande di prova e il log mostra ogni tool chiamato.

## Controllo serale
`domande.md`, `esecuzione.log`, la versione con framework e `confronto.md` presenti; test verdi.
