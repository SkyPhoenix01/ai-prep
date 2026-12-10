# S4G4 — Bonus .NET: lo stesso agente in C#

**Stato:** DA_FARE = True  ← cancella questa riga quando hai finito

## Obiettivo
Rifare in C# l'agente con tool di S3G5. È il tuo vantaggio competitivo: saper portare in .NET quello che il master insegna in Python.

## I mattoni Microsoft
- **Microsoft.Extensions.AI**: l'interfaccia `IChatClient`, uno strato comune per parlare con qualsiasi modello (Anthropic, OpenAI, Azure, Ollama).
- **Microsoft Agent Framework** (`Microsoft.Agents.AI`): agenti, tool e workflow. È il successore di Semantic Kernel e AutoGen.
- I tool sono normali metodi C# con l'attributo `[Description]` sui metodi e sui parametri.

## Cosa fare
1. In questa cartella:
   ```bash
   dotnet new console -n AgenteSpese
   cd AgenteSpese
   dotnet add package Microsoft.Agents.AI --prerelease
   dotnet add package Microsoft.Extensions.AI
   ```
   Aggiungi anche il pacchetto del provider che usi (cerca su NuGet l'integrazione `IChatClient` per Anthropic oppure usa OpenAI/Azure OpenAI).
2. La chiave API va nei **user secrets** (`dotnet user-secrets set ...`), mai nel codice.
3. Implementa due tool: `GetWeather(string citta)` e `Calcola(string espressione)`, come in S3G4.
4. Crea l'agente, registra i tool e fagli la stessa domanda a più passi di S3G5.
5. In `CONFRONTO.md` scrivi 5 righe sulle differenze rispetto alla versione Python.

Riferimenti: la documentazione di Microsoft Agent Framework su Microsoft Learn e la serie "Building Blocks for AI" sul blog .NET.

## Controllo serale
`dotnet build` senza errori in `AgenteSpese/`; nessuna chiave nel codice; `CONFRONTO.md` presente.
