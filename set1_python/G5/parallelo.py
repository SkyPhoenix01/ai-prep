"""S1G5 - async/await e chiamate HTTP in parallelo.

OBIETTIVO
    Scaricare piu' URL contemporaneamente: e' lo schema che userai per chiamare
    API e modelli AI senza aspettare una risposta alla volta.

PARALLELI CON C#
    async def / await       ~ async Task / await
    asyncio.gather(*tasks)  ~ Task.WhenAll(tasks)
    asyncio.run(main())     ~ il punto d'ingresso async (async Task Main)
    httpx.AsyncClient       ~ HttpClient (va chiuso: si usa con `async with`)

COSA FARE
    1. Installa httpx: uv add httpx
    2. Implementa scarica_tutti qui sotto.
    3. Provala con il blocco __main__ su 3 API pubbliche vere.
    4. Cancella la riga DA_FARE = True.

COSA FA scarica_tutti
    - Riceve una lista di URL che rispondono con JSON.
    - Li scarica TUTTI IN PARALLELO con asyncio.gather (i test verificano che
      5 richieste lente non impieghino il tempo di 5 richieste in fila).
    - Restituisce la lista dei JSON (r.json()) NELLO STESSO ORDINE degli URL.
    - Su ogni risposta chiama r.raise_for_status(): se lo status e' >= 400
      deve propagarsi httpx.HTTPStatusError.
    - Parametro client: se viene passato, usa quello (i test passano un client finto);
      se e' None, creane uno tu con `async with httpx.AsyncClient() as client:`.

SUGGERIMENTO DI STRUTTURA
    async def scarica_uno(client, url):
        risposta = await client.get(url)
        ...
    e poi: await asyncio.gather(*(scarica_uno(client, u) for u in urls))
    gather restituisce i risultati nell'ordine in cui gli passi le coroutine.

COME VERIFICARE
    uv run pytest tests/set1/test_g5.py
"""
import asyncio

import httpx

async def call_api(url, client):
    response = await client.get(url)
    response.raise_for_status()
    return response.json()

async def scarica_tutti(urls: list[str], client: httpx.AsyncClient | None = None) -> list[dict]:
    """Scarica tutti gli URL in parallelo e restituisce i JSON nello stesso ordine."""

    if client is not None:
        return await asyncio.gather(*(call_api(u, client) for u in urls))
        

    
    async with httpx.AsyncClient() as client:
        return await asyncio.gather(*(call_api(u, client) for u in urls))
        

if __name__ == "__main__":
    URLS = [
        "https://api.github.com/repos/python/cpython",
        "https://api.github.com/repos/dotnet/runtime",
        "https://api.github.com/repos/microsoft/TypeScript",
    ]
    risultati = asyncio.run(scarica_tutti(URLS))
    for r in risultati:
        print(r["full_name"], r["stargazers_count"])
