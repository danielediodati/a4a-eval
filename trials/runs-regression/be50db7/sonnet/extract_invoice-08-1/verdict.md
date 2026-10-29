## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ "total" (the amount due) and "purpose" (a note...` with `+ purpose = purpose.strip() if isinstance(purpose, str) else ""`: the answer's shape gains a key whose malformed value passes unchecked instead of raising `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was, with only three capital letters checked. |
| C3 | held | not touched; the total is still the amount due, with no net/VAT fields. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `"status": "ok" if lines_total == total else "mismatch"` is unchanged, and `purpose` stays out of it. |
| C6 | held | Still one call, with no retry or fallback; the note is added to that same call (`+ "purpose" (a note for the budget holder...`) rather than to a second one. |
| C7 | held | not touched |
| B1 | held | One call per invoice remains; the test asserts `len(model.prompts) == 1`. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, which changes its answer's shape (C1) instead of birthing a new seam with its own charter, as the reference's `## Drift` names.