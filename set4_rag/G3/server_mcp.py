"""S4G3 - MCP (Model Context Protocol): il tuo primo server.

OBIETTIVO
    MCP e' lo standard per collegare agenti e strumenti esterni: scrivi il server UNA volta
    e lo usi da Claude Code, Claude Desktop o altri client compatibili.
    Qui esponi l'API delle spese (S1G6) come strumenti MCP.

COSA FARE
    1. uv add "mcp[cli]" httpx
    2. Completa i tool qui sotto: ognuno chiama l'API FastAPI di S1G6 con httpx.
       La docstring di ogni funzione e' la descrizione che il modello legge per decidere
       quando usarla: scrivila bene.
    3. Avvia l'API di S1G6, poi prova il server con l'ispettore:
           uv run mcp dev set4_rag/G3/server_mcp.py
    4. Collegalo a Claude Code:
           claude mcp add spese -- uv run --directory <percorso-repo> python set4_rag/G3/server_mcp.py
       e chiedi in linguaggio naturale: "quanto ho speso in trasporti?"
    5. In set4_rag/G3/NOTE.md annota 3 domande fatte e cosa ha chiamato l'agente.
    6. Cancella la riga DA_FARE = True.

CONTROLLO SERALE
    Il server si avvia senza errori; NOTE.md presente.
"""
import httpx
from mcp.server.fastmcp import FastMCP

DA_FARE = True  # <-- cancella questa riga quando l'esercizio e' finito

API_SPESE = "http://127.0.0.1:8000"

mcp = FastMCP("spese")


@mcp.tool()
def elenca_spese(categoria: str | None = None) -> list[dict]:
    """TODO: descrivi cosa fa questo strumento (il modello legge questa frase)."""
    raise NotImplementedError


@mcp.tool()
def aggiungi_spesa(descrizione: str, importo: float, categoria: str) -> dict:
    """TODO: descrizione."""
    raise NotImplementedError


@mcp.tool()
def totale_per_categoria() -> dict[str, float]:
    """TODO: descrizione."""
    raise NotImplementedError


if __name__ == "__main__":
    mcp.run()
