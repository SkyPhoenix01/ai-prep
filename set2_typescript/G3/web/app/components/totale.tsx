import type { Spesa } from "../lib/api";
import { formatEuro } from "../lib/formatEuro";

export function Totale({ spese }: { spese: Spesa[] }) {
  const totale = spese.reduce((somma, spesa) => somma + spesa.importo, 0);

  return (
    <div className="flex items-baseline justify-between border-b border-zinc-300 pb-4 dark:border-zinc-700">
      <span className="text-sm uppercase tracking-wide text-zinc-600 dark:text-zinc-400">Totale</span>
      <span className="font-mono text-3xl font-semibold tabular-nums">{formatEuro(totale)}</span>
    </div>
  );
}
