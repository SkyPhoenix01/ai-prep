import { expect, test, vi } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import { Scontrino } from "./scontrino";

const spesa = { id: 4, descrizione: "Pane", importo: 2.5, categoria: "Cibo" };

test("il primo click chiede conferma, il secondo elimina", () => {
  const onDelete = vi.fn();
  render(
    <ul>
      <Scontrino spesa={spesa} onDelete={onDelete} />
    </ul>,
  );

  const button = screen.getByRole("button", { name: "Elimina Pane" });
  expect(button.textContent).toBe("-");

  fireEvent.click(button);
  expect(onDelete).not.toHaveBeenCalled();
  const confirm = screen.getByRole("button", { name: "Conferma eliminazione di Pane" });
  expect(confirm.textContent).toBe("x");

  fireEvent.click(confirm);
  expect(onDelete).toHaveBeenCalledWith(4);
});

test("uscendo con il mouse la conferma si annulla", () => {
  render(
    <ul>
      <Scontrino spesa={spesa} onDelete={vi.fn()} />
    </ul>,
  );

  fireEvent.click(screen.getByRole("button", { name: "Elimina Pane" }));
  fireEvent.mouseLeave(screen.getByRole("listitem"));

  expect(screen.getByRole("button", { name: "Elimina Pane" }).textContent).toBe("-");
});
