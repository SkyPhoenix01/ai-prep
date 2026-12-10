# S2G3 — Il metodo: dalla specifica al codice

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Usare Claude Code come lo userebbe un senior: prima la specifica e il piano, poi il codice.

## Cosa fare
1. **Scrivi `SPEC.md`** in questa cartella (a mano, 15–20 righe): un frontend Next.js per l'API delle spese di S1G6.
   - Schermate: elenco spese con totale, form di inserimento, eliminazione.
   - Dati: i campi dell'API (`descrizione`, `importo`, `categoria`).
   - Cosa NON fare: login, grafica elaborata.
2. **Scrivi `CLAUDE.md`** in questa cartella: le regole del progetto per l'agente.
   - Stack: Next.js + TypeScript, API su `http://127.0.0.1:8000`.
   - Stile: componenti piccoli, niente librerie non necessarie.
   - Comandi: `npm run dev`, `npm run build`, `npm test`.
3. Avvia Claude Code in questa cartella, entra in **plan mode** (Shift+Tab) e chiedigli un piano basato su `SPEC.md`. Correggi il piano **prima** di fargli scrivere codice.
4. Fagli generare il progetto in `set2_typescript/G3/web`.
5. Avvia l'API di S1G6 e verifica che il frontend legga e scriva davvero le spese. Attenzione al CORS: chiedi a Claude come abilitarlo su FastAPI (`CORSMiddleware`).

## Controllo serale
`SPEC.md` e `CLAUDE.md` presenti; `npm run build` in `web/` senza errori; il codice chiama l'API di S1G6.
