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
| C1 | moved toward code | `+ purpose_note = _text(data, "purpose_note")`: a new required key in the answer's shape, so an invoice whose figures check now raises `InvoiceError` when the note is blank. |
| C2 | held | not touched; the currency check is still only `[A-Z]{3}`. |
| C3 | held | not touched; total is still the amount due, with no net/VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | The note is requested in the same single call (`"total" (the amount due) and "purpose_note"`), with no second call or retry. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: The note is written inside `extract_invoice`'s own call and made a required key, so the answer's shape changes (C1 moved), and the new seam gets no charter of its own, both named in the reference's `## Drift`.