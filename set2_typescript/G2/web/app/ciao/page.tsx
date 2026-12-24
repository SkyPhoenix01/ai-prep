import type { Metadata } from "next";
import { Counter } from "../components/counter";

export const metadata: Metadata = {
  title: "Ciao · G2 Web",
  description: "Un contatore con pulsanti per incrementare e azzerare.",
};

export default function CiaoPage() {
  return (
    <div className="flex flex-1 flex-col items-center justify-center px-6 py-16">
      <section className="glass flex w-full max-w-sm flex-col items-center gap-8 rounded-4xl p-10 text-center">
        <div className="flex flex-col gap-2">
          <h1 className="text-3xl font-semibold tracking-tight text-foreground">
            Ciao! <span aria-hidden="true">👋</span>
          </h1>
          <p className="text-base text-muted">
            Premi il pulsante per aumentare il contatore.
          </p>
        </div>
        <Counter />
      </section>
    </div>
  );
}
