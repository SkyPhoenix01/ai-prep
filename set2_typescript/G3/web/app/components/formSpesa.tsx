"use client";

import { useState } from "react";
import type { NuovaSpesa } from "../lib/api";

type FormSpesaProps = {
  onSubmit: (spesa: NuovaSpesa) => Promise<void>;
  onCancel: () => void;
};

const inputClass =
  "rounded border border-zinc-300 bg-background px-3 py-2 text-foreground dark:border-zinc-700";

export function FormSpesa({ onSubmit, onCancel }: FormSpesaProps) {
  const [descrizione, setDescrizione] = useState("");
  const [importo, setImporto] = useState("");
  const [categoria, setCategoria] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);

  return (
    <form
      noValidate
      className="flex flex-col gap-3 rounded border border-zinc-300 p-4 dark:border-zinc-700"
      onSubmit={async (event) => {
        event.preventDefault();
        const valore = Number(importo);
        if (!descrizione.trim() || !categoria.trim() || !importo) {
          setError("Compila tutti i campi");
          return;
        }
        if (!(valore > 0)) {
          setError("L'importo deve essere maggiore di zero");
          return;
        }
        setError(null);
        setSaving(true);
        try {
          await onSubmit({ descrizione: descrizione.trim(), importo: valore, categoria: categoria.trim() });
        } catch (err) {
          setError(err instanceof Error ? err.message : "Errore nel salvataggio");
          setSaving(false);
        }
      }}
    >
      <label className="flex flex-col gap-1 text-sm">
        Descrizione
        <input className={inputClass} value={descrizione} onChange={(e) => setDescrizione(e.target.value)} />
      </label>
      <label className="flex flex-col gap-1 text-sm">
        Importo (€)
        <input
          className={inputClass}
          type="number"
          inputMode="decimal"
          min="0.01"
          step="0.01"
          value={importo}
          onChange={(e) => setImporto(e.target.value)}
        />
      </label>
      <label className="flex flex-col gap-1 text-sm">
        Categoria
        <input className={inputClass} value={categoria} onChange={(e) => setCategoria(e.target.value)} />
      </label>
      {error && (
        <p role="alert" className="text-sm text-red-600 dark:text-red-400">
          {error}
        </p>
      )}
      <div className="flex gap-3">
        <button
          type="submit"
          disabled={saving}
          className="rounded bg-zinc-900 px-4 py-2 text-sm font-medium text-white disabled:opacity-50 dark:bg-zinc-100 dark:text-zinc-900"
        >
          {saving ? "Salvataggio…" : "Salva"}
        </button>
        <button
          type="button"
          onClick={onCancel}
          className="rounded border border-zinc-300 px-4 py-2 text-sm font-medium dark:border-zinc-700"
        >
          Annulla
        </button>
      </div>
    </form>
  );
}
