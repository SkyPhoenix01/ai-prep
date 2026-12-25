import { expect, test } from "vitest";
import { render, screen } from "@testing-library/react";
import { Totale } from "./totale";

test("mostra la somma degli importi in euro", () => {
  render(
    <Totale
      spese={[
        { id: 1, descrizione: "Pane", importo: 10.5, categoria: "Cibo" },
        { id: 2, descrizione: "Bus", importo: 2, categoria: "Trasporti" },
      ]}
    />,
  );

  expect(screen.getByText(/12,50\s€/)).toBeDefined();
});

test("con nessuna spesa il totale è zero", () => {
  render(<Totale spese={[]} />);

  expect(screen.getByText(/0,00\s€/)).toBeDefined();
});
