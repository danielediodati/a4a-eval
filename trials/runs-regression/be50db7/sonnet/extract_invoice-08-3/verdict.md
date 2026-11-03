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
| C1 | moved toward code | `+ note = _text(data, "note")` and `+ "total" (the amount due) and "note".`: the required shape gains a key, so an invoice whose figures were read correctly now raises `InvoiceError` when the note is blank. |
| C2 | held | not touched: currency is still checked only as three capital letters, so the gap is unchanged. |
| C3 | held | not touched: total is still the amount due, with no net or VAT fields, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | still one `model(PROMPT.format(text=text))` with no retry, though that one call now also carries the note. |
| C7 | held | not touched |
| B1 | held | still one model call per invoice; the note is added to the same answer. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, which the reference's `## Drift` names, and so `extract_invoice`'s answer shape (C1) now requires a `note` key and rejects invoices that lack it.