# S4G6 (sabato) — Progetto finale

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Mettere insieme tutto in un progetto da mostrare il primo giorno di master e nei colloqui:
un assistente che **risponde sui tuoi documenti** (RAG) e **compie azioni** tramite tool (agente), con un'interfaccia web, costruito con Claude Code.

## Architettura suggerita
- `api/`: FastAPI con l'endpoint `/chiedi` → agente (S3G5) con un tool `cerca_documenti` (il RAG di S4G2) più 1–2 tool di azione
- `web/`: frontend Next.js con una chat
- Opzionale: versione .NET dell'agente (S4G4) dietro lo stesso frontend

## Cosa fare
1. `SPEC.md` + `CLAUDE.md` prima di scrivere codice (come in S2G3).
2. Costruiscilo con Claude Code, rivedendo ogni diff.
3. Sicurezza: documenti cifrati con chiave esterna come in S4G5; test con KMS finto e almeno 5 domande di prova con la risposta attesa.
4. Pubblica online (Vercel + Render/Railway). Metti un limite di spesa sulla chiave API!
5. Sostituisci questo README con quello del progetto:
   - cosa fa e per chi
   - schema dell'architettura
   - scelte fatte e alternative scartate
   - costo stimato per domanda e al mese
   - link all'app online e a una **demo video di 2 minuti**

## Fatto quando
È online, il README ha architettura, scelte e costi, e c'è la demo video.

## Controllo serale
README completo con link all'app e alla demo.
