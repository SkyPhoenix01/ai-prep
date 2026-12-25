export type Spesa = {
  id: number;
  descrizione: string;
  importo: number;
  categoria: string;
};

export type NuovaSpesa = Omit<Spesa, "id">;

export const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

async function send(path: string, init?: RequestInit) {
  try {
    return await fetch(`${apiUrl}${path}`, init);
  } catch {
    throw new Error(`Impossibile contattare l'API su ${apiUrl}`);
  }
}

export async function getSpese(): Promise<Spesa[]> {
  const res = await send("/spese");
  if (!res.ok) throw new Error(`Errore nel caricamento delle spese (${res.status})`);
  return res.json();
}

export async function addSpesa(spesa: NuovaSpesa): Promise<Spesa> {
  const res = await send("/spese", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(spesa),
  });
  if (res.status === 422) throw new Error("Dati non validi: controlla i campi");
  if (!res.ok) throw new Error(`Errore nel salvataggio (${res.status})`);
  return res.json();
}

export async function deleteSpesa(id: number): Promise<void> {
  const res = await send(`/spese/${id}`, { method: "DELETE" });
  if (res.status === 404) throw new Error("Spesa non trovata");
  if (!res.ok) throw new Error(`Errore nell'eliminazione (${res.status})`);
}
