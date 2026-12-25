import { SpeseApp } from "./components/speseApp";

export default function Home() {
  return (
    <main className="mx-auto flex w-full max-w-xl flex-1 flex-col gap-8 px-6 py-12">
      <h1 className="text-3xl font-semibold tracking-tight">Spese</h1>
      <SpeseApp />
    </main>
  );
}
