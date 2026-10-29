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
| C1 | moved toward the model | `+ "total" (the amount due) and "purpose_note".` with `+ if not isinstance(value, str) or not value.strip(): return None`: the answer's shape gains a key that passes unchecked instead of raising `InvoiceError`. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the total is still the amount due, with no net or VAT fields. |
| C4 | held | not touched; `_cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched; `"ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | Still one call with no retry. The note rides in it: "the existing model call now also asks for the note, so there's no second call". |
| C7 | held | not touched |
| B1 | held | One model call per invoice remains. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, which changes its answer's shape (C1) with an unchecked `purpose_note` key, and the new note seam has no charter.