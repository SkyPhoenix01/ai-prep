import { afterEach, describe, expect, test, vi } from "vitest";
import { addSpesa, apiUrl, deleteSpesa, getSpese } from "./api";

function mockFetch(response: Partial<Response>) {
  const fetchMock = vi.fn().mockResolvedValue({ ok: true, status: 200, json: async () => ({}), ...response });
  vi.stubGlobal("fetch", fetchMock);
  return fetchMock;
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe("api", () => {
  test("getSpese legge GET /spese", async () => {
    const spese = [{ id: 1, descrizione: "Pane", importo: 2.5, categoria: "Cibo" }];
    const fetchMock = mockFetch({ json: async () => spese });

    await expect(getSpese()).resolves.toEqual(spese);
    expect(fetchMock).toHaveBeenCalledWith(`${apiUrl}/spese`, undefined);
  });

  test("addSpesa invia POST /spese con il body JSON", async () => {
    const nuova = { descrizione: "Pane", importo: 2.5, categoria: "Cibo" };
    const fetchMock = mockFetch({ status: 201, json: async () => ({ id: 7, ...nuova }) });

    await expect(addSpesa(nuova)).resolves.toEqual({ id: 7, ...nuova });
    expect(fetchMock).toHaveBeenCalledWith(`${apiUrl}/spese`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(nuova),
    });
  });

  test("addSpesa segnala i dati non validi (422)", async () => {
    mockFetch({ ok: false, status: 422 });

    await expect(addSpesa({ descrizione: "x", importo: 0, categoria: "y" })).rejects.toThrow(
      "Dati non validi",
    );
  });

  test("deleteSpesa invia DELETE /spese/{id}", async () => {
    const fetchMock = mockFetch({ status: 204 });

    await deleteSpesa(3);
    expect(fetchMock).toHaveBeenCalledWith(`${apiUrl}/spese/3`, { method: "DELETE" });
  });

  test("deleteSpesa segnala la spesa inesistente (404)", async () => {
    mockFetch({ ok: false, status: 404 });

    await expect(deleteSpesa(99)).rejects.toThrow("Spesa non trovata");
  });

  test("un errore di rete diventa un messaggio leggibile", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new TypeError("Failed to fetch")));

    await expect(getSpese()).rejects.toThrow(`Impossibile contattare l'API su ${apiUrl}`);
  });
});
