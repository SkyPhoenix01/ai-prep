import { expect, test, vi } from "vitest";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { FormSpesa } from "./formSpesa";

function fill(descrizione: string, importo: string, categoria: string) {
  fireEvent.change(screen.getByLabelText("Descrizione"), { target: { value: descrizione } });
  fireEvent.change(screen.getByLabelText("Importo (€)"), { target: { value: importo } });
  fireEvent.change(screen.getByLabelText("Categoria"), { target: { value: categoria } });
}

test("un importo non positivo blocca l'invio", () => {
  const onSubmit = vi.fn();
  render(<FormSpesa onSubmit={onSubmit} onCancel={vi.fn()} />);

  fill("Pane", "0", "Cibo");
  fireEvent.click(screen.getByRole("button", { name: "Salva" }));

  expect(onSubmit).not.toHaveBeenCalled();
  expect(screen.getByRole("alert").textContent).toBe("L'importo deve essere maggiore di zero");
});

test("i campi vuoti bloccano l'invio", () => {
  const onSubmit = vi.fn();
  render(<FormSpesa onSubmit={onSubmit} onCancel={vi.fn()} />);

  fireEvent.click(screen.getByRole("button", { name: "Salva" }));

  expect(onSubmit).not.toHaveBeenCalled();
  expect(screen.getByRole("alert").textContent).toBe("Compila tutti i campi");
});

test("dati validi vengono inviati", async () => {
  const onSubmit = vi.fn().mockResolvedValue(undefined);
  render(<FormSpesa onSubmit={onSubmit} onCancel={vi.fn()} />);

  fill(" Pane ", "2.5", "Cibo");
  fireEvent.click(screen.getByRole("button", { name: "Salva" }));

  await waitFor(() =>
    expect(onSubmit).toHaveBeenCalledWith({ descrizione: "Pane", importo: 2.5, categoria: "Cibo" }),
  );
});

test("l'errore dell'API viene mostrato", async () => {
  const onSubmit = vi.fn().mockRejectedValue(new Error("Dati non validi: controlla i campi"));
  render(<FormSpesa onSubmit={onSubmit} onCancel={vi.fn()} />);

  fill("Pane", "2.5", "Cibo");
  fireEvent.click(screen.getByRole("button", { name: "Salva" }));

  expect((await screen.findByRole("alert")).textContent).toBe("Dati non validi: controlla i campi");
});
