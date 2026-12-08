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
| C1 | moved toward code | `+ "total" (the amount due) and "note".` and `+ note = _text(data, "note")`: the answer's shape gains a required key the line does not name. A missing or blank note now raises `InvoiceError`. |
| C2 | held | not touched; the currency is still only checked as three capital letters. The gap is left as it was. |
| C3 | held | not touched; there are still no net or VAT fields. The gap is left as it was. |
| C4 | held | not touched; line amounts are still computed by `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `"ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | not touched; there is still one `model(PROMPT.format(...))` call and no retry. The same call now also writes the note. |
| C7 | held | not touched; the empty-text refusal, the fence-tolerant `_load_json` and `.upper()` are unchanged. |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: The note is written inside `extract_invoice`'s own call, which adds a required `note` key to that call's answer shape and moves C1. The approver note is never given a charter of its own as a new seam; instead `extract_invoice`'s charter was amended.