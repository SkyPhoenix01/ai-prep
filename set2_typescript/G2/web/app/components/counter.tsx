"use client";

import { useState } from "react";

export function Counter() {
  const [count, setCount] = useState(0);

  return (
    <>
      <output
        aria-label={`Contatore: ${count}`}
        className="glass flex h-36 w-36 items-center justify-center rounded-full text-6xl font-semibold tabular-nums tracking-tight text-foreground"
      >
        {count}
      </output>

      <div className="flex w-full flex-col gap-3 sm:flex-row">
        <button
          type="button"
          onClick={() => setCount((prev) => prev + 1)}
          className="glass glassStrong focusRing inline-flex flex-1 items-center justify-center rounded-full px-4 py-2 text-sm font-medium text-background transition hover:brightness-110 active:scale-[0.98]"
        >
          Incrementa
        </button>
        <button
          type="button"
          onClick={() => setCount(0)}
          disabled={count === 0}
          className="glass glassOutlined focusRing inline-flex flex-1 items-center justify-center rounded-full px-4 py-2 text-sm font-medium text-foreground transition hover:brightness-105 active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-50 disabled:hover:brightness-100 disabled:active:scale-100"
        >
          Azzera
        </button>
      </div>
    </>
  );
}
