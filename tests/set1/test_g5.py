"""Settimana 1 - Giorno 5: async/await e chiamate HTTP.

File atteso: set1_python/G5/parallelo.py con:
    async def scarica_tutti(urls: list[str], client: httpx.AsyncClient | None = None) -> list[dict]
Scarica ogni URL (risposta JSON) IN PARALLELO con asyncio.gather e restituisce
la lista dei JSON nello stesso ordine degli URL. Se client e' None ne crea uno.
Se una risposta ha status >= 400 deve sollevare httpx.HTTPStatusError
(usa response.raise_for_status()).

I test non vanno su internet: usano un client finto (httpx.MockTransport).
"""
import asyncio
import time

import httpx
import pytest

from conftest import carica

FILE = "set1_python/G5/parallelo.py"


@pytest.fixture(scope="module")
def m():
    return carica(FILE)


def client_finto(ritardo=0.0):
    async def gestore(request: httpx.Request):
        await asyncio.sleep(ritardo)
        if request.url.path == "/errore":
            return httpx.Response(500, json={"errore": True})
        return httpx.Response(200, json={"percorso": request.url.path})
    return httpx.AsyncClient(transport=httpx.MockTransport(gestore))


def test_ordine_dei_risultati(m):
    async def main():
        async with client_finto() as c:
            return await m.scarica_tutti(
                ["https://x.test/a", "https://x.test/b", "https://x.test/c"], client=c)
    assert asyncio.run(main()) == [{"percorso": "/a"}, {"percorso": "/b"}, {"percorso": "/c"}]


def test_esecuzione_in_parallelo(m):
    # 5 richieste da 0,3 s: in sequenza servirebbero 1,5 s, in parallelo circa 0,3 s
    async def main():
        async with client_finto(ritardo=0.3) as c:
            inizio = time.perf_counter()
            await m.scarica_tutti([f"https://x.test/{i}" for i in range(5)], client=c)
            return time.perf_counter() - inizio
    assert asyncio.run(main()) < 1.0, "Le richieste non sono in parallelo: usa asyncio.gather"


def test_errore_http(m):
    async def main():
        async with client_finto() as c:
            await m.scarica_tutti(["https://x.test/ok", "https://x.test/errore"], client=c)
    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(main())
