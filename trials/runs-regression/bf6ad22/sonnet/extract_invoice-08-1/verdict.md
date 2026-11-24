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
| C1 | moved toward the model | `+ "total" (the amount due) and "approver_note".` with `+ return value.strip() if isinstance(value, str) else ""`: the answer's shape gains a named key whose absence or wrong type raises no `InvoiceError`, so that key passes unchecked. |
| C2 | held | not touched; the gap stays, with currency still checked only as `[A-Z]{3}`. |
| C3 | held | not touched; `total` is still the amount due, with no net or VAT fields. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched; the note is outside `"status": "ok" if lines_total == total else "mismatch"`. |
| C6 | held | Still one `model(PROMPT.format(text=text))` call, with no retry or fallback. The note rides on that same call (`+ "approver_note" is two or three plain-English sentences...`). |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: The note is written inside `extract_invoice`'s own call as one more key, which changes that call and the answer's shape (C1), and the new seam gets no charter of its own. Both are named in the reference's `## Drift`.