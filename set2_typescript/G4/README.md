# S2G4 — Revisione, test e debug del codice generato

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Imparare a non fidarsi ciecamente: il codice generato va letto, testato e corretto.

## Cosa fare
1. Copia (o continua) il progetto di S2G3 in `set2_typescript/G4/web`.
2. Chiedi a Claude Code di aggiungere test automatici (Vitest + Testing Library) e lo script `npm test`.
3. **Leggi ogni diff** prima di accettarlo. Checklist di revisione:
   - [ ] nessun segreto o URL di produzione scritto nel codice (usa `.env.local`)
   - [ ] gli input del form sono validati (importo > 0, campi obbligatori)
   - [ ] gli errori dell'API sono gestiti e mostrati all'utente, non ignorati
   - [ ] niente codice morto o dipendenze inutili
4. Introduci di proposito un bug (es. il totale ignora l'ultima spesa) e fai trovare il problema all'agente partendo dal test che fallisce.
5. Regola pratica: se dopo 3 tentativi l'errore resta, leggi il codice e intervieni tu.
6. Annota in `REVISIONE.md` 3 problemi che hai trovato nel codice generato e come li hai risolti.

## Controllo serale
`npm test` in `web/` verde; nessun segreto nel codice; `REVISIONE.md` presente.
