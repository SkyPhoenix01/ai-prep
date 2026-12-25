"use client";

import { useState } from "react";
import type { Spesa } from "../lib/api";
import { formatEuro } from "../lib/formatEuro";

type ScontrinoProps = {
  spesa: Spesa;
  onDelete: (id: number) => void;
};

export function Scontrino({ spesa, onDelete }: ScontrinoProps) {
  const [confirming, setConfirming] = useState(false);

  return (
    <li
      className="group relative border border-dashed border-zinc-400 bg-white p-4 font-mono text-zinc-900"
      onMouseLeave={() => setConfirming(false)}
      onBlur={(event) => {
        if (!event.currentTarget.contains(event.relatedTarget)) setConfirming(false);
      }}
    >
      <div className="flex items-baseline justify-between gap-4">
        <span className="font-semibold">{spesa.descrizione}</span>
        <span className="tabular-nums">{formatEuro(spesa.importo)}</span>
      </div>
      <div className="mt-1 text-xs uppercase tracking-wide text-zinc-600">{spesa.categoria}</div>
      <button
        type="button"
        aria-label={
          confirming ? `Conferma eliminazione di ${spesa.descrizione}` : `Elimina ${spesa.descrizione}`
        }
        onClick={() => (confirming ? onDelete(spesa.id) : setConfirming(true))}
        className={`absolute -right-3 -top-3 flex h-7 w-7 items-center justify-center rounded-full text-sm font-bold shadow focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-zinc-900 ${
          confirming
            ? "bg-red-600 text-white"
            : "bg-zinc-800 text-white opacity-0 group-hover:opacity-100 group-focus-within:opacity-100"
        }`}
      >
        {confirming ? "x" : "-"}
      </button>
    </li>
  );
}
