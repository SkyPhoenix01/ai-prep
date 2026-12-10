/**
 * S2G1 - TypeScript essenziale.
 *
 * OBIETTIVO
 *   Riscrivere in TypeScript i modelli Prodotto / RigaOrdine / Ordine di S1G3.
 *   TypeScript l'ha progettato Anders Hejlsberg (lo stesso di C#): lo leggerai quasi subito.
 *
 * COSA STUDIARE
 *   - tipi base, interface vs type, union type ("bar" | "ristorante"), optional (campo?: string)
 *   - generics (Array<T>, Promise<T>), async/await, import/export di moduli, npm
 *   - differenze con C#: i tipi esistono solo in compilazione (spariscono nel JavaScript),
 *     niente overloading "vero", null e undefined sono due cose diverse.
 *
 * COSA FARE
 *   1. In questa cartella:  npm init -y  &&  npm install --save-dev typescript
 *   2. Completa le interfacce e le funzioni qui sotto (nomi esattamente cosi').
 *   3. Verifica che compili in modalita' rigorosa:
 *        npx tsc --noEmit --strict modelli.ts
 *   4. Cancella la riga DA_FARE.
 *
 * CONTROLLO SERALE
 *   `npx tsc --noEmit --strict` senza errori, interfacce Prodotto e Ordine presenti.
 */

export const DA_FARE = true; // <-- cancella questa riga quando l'esercizio e' finito

export interface Prodotto {
  // TODO: nome (string), prezzo (number), categoria (string)
}

export interface RigaOrdine {
  // TODO: prodotto (Prodotto), quantita (number)
}

export interface Ordine {
  // TODO: id (number), righe (RigaOrdine[])
}

/** Somma di prezzo * quantita, arrotondata a 2 decimali (come Ordine.totale() in Python). */
export function totale(ordine: Ordine): number {
  throw new Error("Da implementare");
}

/**
 * Valida un oggetto qualsiasi (es. arrivato da JSON) e restituisce un Prodotto,
 * oppure lancia un Error se: nome vuoto, prezzo <= 0 o non numerico.
 * E' la versione "a mano" di quello che Pydantic faceva da solo.
 * (Per curiosita': la libreria zod fa in TS quello che Pydantic fa in Python.)
 */
export function validaProdotto(dati: unknown): Prodotto {
  throw new Error("Da implementare");
}
