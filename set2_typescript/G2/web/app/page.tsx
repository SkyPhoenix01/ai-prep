import Link from "next/link";

export default function Home() {
  return (
    <div className="flex flex-1 flex-col items-center px-6 py-24">
      <main className="flex w-full max-w-3xl flex-col gap-12">
        <div className="flex flex-col gap-4">
          <h1 className="text-4xl font-semibold tracking-tight text-foreground">
            G2 Web
          </h1>
          <p className="max-w-xl text-lg leading-8 text-muted">
            App di esercitazione con Next.js, React e Tailwind. Scegli una pagina
            qui sotto, oppure cambia tema con l&apos;interruttore in alto a destra.
          </p>
        </div>

        <section aria-labelledby="pagine" className="flex flex-col gap-4">
          <h2 id="pagine" className="text-sm font-medium uppercase tracking-wide text-muted">
            Pagine
          </h2>
          <ul className="grid gap-4 sm:grid-cols-2">
            <li>
              <Link
                href="/ciao"
                className="glass focusRing group flex h-full flex-col gap-2 rounded-3xl p-6 transition-transform hover:-translate-y-0.5"
              >
                <span className="flex items-center justify-between text-lg font-semibold text-foreground">
                  Ciao
                  <span
                    aria-hidden="true"
                    className="text-muted transition-transform group-hover:translate-x-1"
                  >
                    →
                  </span>
                </span>
                <span className="text-sm leading-6 text-muted">
                  Un contatore con pulsanti per incrementare e azzerare.
                </span>
              </Link>
            </li>
          </ul>
        </section>
      </main>
    </div>
  );
}
