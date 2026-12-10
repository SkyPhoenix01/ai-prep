# S2G2 — React/Next.js in un'ora + primi passi con Claude Code

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Capire abbastanza React e Next.js da leggere il codice che genera l'AI, e iniziare a usare Claude Code.

## Cosa studiare (circa 1 ora)
- **Componenti**: funzioni che restituiscono JSX (HTML dentro TypeScript). Simile a un componente Blazor/Razor.
- **Props**: i parametri di un componente.
- **Stato**: `useState` per i dati che cambiano; quando cambia, il componente si ridisegna.
- **Routing di Next.js**: ogni cartella in `app/` con un `page.tsx` è una pagina (`app/spese/page.tsx` → `/spese`).

## Cosa fare
1. In questa cartella crea un progetto:
   ```bash
   npx create-next-app@latest web --typescript --eslint --app --tailwind --no-src-dir
   ```
2. Avvialo con `cd web && npm run dev` e apri http://localhost:3000.
3. Aggiungi tu, **senza AI**, una pagina `/ciao` con un contatore (`useState`) e un pulsante.
4. Installa Claude Code (se non l'hai fatto) e segui il corso gratuito **Claude Code 101** di Anthropic.
5. Prova Claude Code su questo progetto: chiedigli di spiegarti la struttura delle cartelle, poi di aggiungere una seconda pagina.

## Controllo serale
`npm run build` dentro `set2_typescript/G2/web` termina senza errori.
