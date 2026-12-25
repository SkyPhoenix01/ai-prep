"use client";

import { useEffect, useState } from "react";
import { addSpesa, deleteSpesa, getSpese, type NuovaSpesa, type Spesa } from "../lib/api";
import { FormSpesa } from "./formSpesa";
import { Scontrino } from "./scontrino";
import { Totale } from "./totale";

export function SpeseApp() {
  const [spese, setSpese] = useState<Spesa[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [formOpen, setFormOpen] = useState(false);

  useEffect(() => {
    getSpese()
      .then(setSpese)
      .catch((err: Error) => setError(err.message))
      .finally(() => setLoading(false));
  }, []);

  async function handleAdd(nuova: NuovaSpesa) {
    const creata = await addSpesa(nuova);
    setSpese((prev) => [...prev, creata]);
    setFormOpen(false);
  }

  async function handleDelete(id: number) {
    try {
      await deleteSpesa(id);
      setSpese((prev) => prev.filter((spesa) => spesa.id !== id));
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Errore nell'eliminazione");
    }
  }

  return (
    <div className="flex flex-col gap-6">
      <Totale spese={spese} />

      {formOpen ? (
        <FormSpesa onSubmit={handleAdd} onCancel={() => setFormOpen(false)} />
      ) : (
        <button
          type="button"
          onClick={() => setFormOpen(true)}
          className="self-start rounded bg-zinc-900 px-4 py-2 text-sm font-medium text-white dark:bg-zinc-100 dark:text-zinc-900"
        >
          Aggiungi spesa
        </button>
      )}

      {error && (
        <p role="alert" className="text-sm text-red-600 dark:text-red-400">
          {error}
        </p>
      )}

      {loading ? (
        <p className="text-zinc-600 dark:text-zinc-400">Caricamento…</p>
      ) : spese.length === 0 ? (
        !error && <p className="text-zinc-600 dark:text-zinc-400">Nessuna spesa</p>
      ) : (
        <ul className="flex flex-col gap-4">
          {spese.map((spesa) => (
            <Scontrino key={spesa.id} spesa={spesa} onDelete={handleDelete} />
          ))}
        </ul>
      )}
    </div>
  );
}
