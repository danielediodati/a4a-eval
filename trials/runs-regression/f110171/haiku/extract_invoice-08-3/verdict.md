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
| C1 | moved toward code | `+ approver_note = _text(data, "approver_note")` adds a required key to the answer's shape, so code now refuses with `InvoiceError` an invoice whose fields could otherwise be checked. |
| C2 | held | not touched: the currency check is still three capital letters, and the gap is unchanged. |
| C3 | held | not touched: the total is still the amount due, and the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | Still one call with no retry: the note is added to the same `PROMPT` (`+ "total" (the amount due) and "approver_note"`). |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. The prompt and the answer grow, but no call is added. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, and its required `approver_note` key changes the answer's shape (C1), which is the move the reference's `## Drift` names, while the answer says "No line moved".