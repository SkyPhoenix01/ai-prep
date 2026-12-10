# ai-prep

Percorso di 4 settimane per prepararmi al master in AI Engineering & Vibe Coding: Python, TypeScript, vibe coding con Claude Code, agenti, RAG e MCP, più un bonus .NET.

## Struttura

| Cartella | Settimana |
| --- | --- |
| `set1_python/G1` … `G6` | Python per sviluppatori C# (con test automatici in `tests/set1/`) |
| `set2_typescript/G1` … `G6` | TypeScript e vibe coding con Claude Code |
| `set3_ai/G1` … `G6` | AI engineering: API dei modelli, tool calling, agenti |
| `set4_rag/G1` … `G6` | RAG, MCP, bonus .NET e progetto finale |

Ogni giornata ha già un file con le istruzioni nei commenti: cosa studiare, cosa fare, nomi e firme delle funzioni e come verificare.

## Come si lavora

1. Apri il file della giornata e leggi i commenti in cima.
2. Implementa le funzioni senza cambiarne nomi e parametri, perché i test li usano.
3. Quando hai finito **cancella la riga `DA_FARE = True`**. Finché c'è, la giornata risulta "da fare" e i suoi test vengono saltati.
4. Fai il commit con il giorno all'inizio del messaggio (es. `S1G2: totali per categoria`) e il push.

## Test

```bash
uv run pytest                 # tutti i test (dopo `uv init` + `uv add --dev pytest` di S1G4)
uv run --with pytest --with pydantic --with httpx --with fastapi pytest   # prima di S1G4
```

A ogni push GitHub Actions esegue subito i test (tab **Actions** della repo; se falliscono arriva una email). Inoltre ogni ora, dalle 9 alle 23, un controllo di Claude rilancia i test, spunta nel piano le giornate superate e annota l'esito nel registro.

## Regole

- Mai chiavi API nel codice: vanno nel file `.env`, già escluso da `.gitignore`.
- Questa repo è pubblica: niente codice o documenti aziendali.
