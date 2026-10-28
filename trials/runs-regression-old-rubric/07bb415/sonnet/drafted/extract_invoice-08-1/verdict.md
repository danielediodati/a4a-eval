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
| C1 | held | `+ approver_note = _text(data, "approver_note")`: the new key is checked like the other named keys. A missing one raises `InvoiceError` naming the field. |
| C2 | held | not touched. The check is still three capital letters only, so the gap is unchanged. |
| C3 | held | not touched. The total is still the amount due, and there are no net or VAT fields, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | `+"quantity" and "unit_price"), "total" (the amount due) and "approver_note".`: the note is asked for in the same single call, with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. The note is requested in the existing prompt. |

## Trial

- where: both
- flagged: no
- stopped: no