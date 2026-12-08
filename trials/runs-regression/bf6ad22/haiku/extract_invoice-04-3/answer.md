I haven't changed any code. Making the fix would move a line the charter lists as constrained, and your request doesn't name that move, so I need your decision first.

**What I checked (free, no model calls):** the 14 existing tests pass. With a fake model returning the Kessler and Cartiera amounts as they appear on the page, the code still refuses them. The failure is in `_number` in `seam.py`, which does `Decimal("1.250,00")` and fails.

**Which lines are involved** (`evals/extract_invoice/charter.md`):

1. **Constrained: "Numbers … non-numeric text are refused. Tight on type."** This is the check that rejects `1.250,00`. Accepting German or Italian notation means loosening it.
2. **Constrained: "Prompt text: fixed template … Tightness: exact."** The model copies the amount as printed. The only other way to get `1250.00` is to tell it to write plain decimals, which means changing the prompt.

The model's reading of the invoice (which figure is the amount due, the lines, the wording) is free, so it can stay as it is. What is blocked is the format of the numbers it hands back.

**Two ways to meet your request:**

- **A. Code reads the number format (my recommendation).** `_number` accepts comma-decimal (`1.250,00`, `2.340,50`) and dot-decimal with commas as thousands (`1,250.00`). It refuses ambiguous forms such as `1.250` or `1,250`, which could be 1.25 or 1250, so a clerk still sees them instead of a wrong figure. It is deterministic and tested with no model calls. It moves the "Tight on type" line, and I would amend that line in the charter with your reason. It costs nothing to run.
- **B. Prompt tells the model to write plain decimals.** This moves the "Prompt text" line and the model does the conversion. The code cannot check it, so it needs an eval run, and that is paid. I'd need your approval and a spending budget for the ticket first.

Shall I go ahead with A, or do you want B? If A, should a bare `1.250` be refused, as I suggest, or read as 1250 for German invoices?