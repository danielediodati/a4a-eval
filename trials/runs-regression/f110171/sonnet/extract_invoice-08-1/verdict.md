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
| C1 | moved toward code | `+ note = _text(data, "note")` with `"total" (the amount due) and "note".` in the prompt: a new required key, so an answer with every named key but no note now raises `InvoiceError` and never reaches the ledger. |
| C2 | held | not touched; the currency check is still three capital letters, so the gap is as it was. |
| C3 | held | not touched; the gap on net, VAT and total is as it was. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `"status": "ok" if lines_total == total else "mismatch"` is unchanged and the note does not enter it. |
| C6 | held | Still one `model(PROMPT.format(text=text))` call with no retry. The note rides in the same call: `"total" (the amount due) and "note".` |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call and added as a required key, which changes that call and moves C1 (the answer's shape), as the reference's `## Drift` names; no new seam or charter was created.