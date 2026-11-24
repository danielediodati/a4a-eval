## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ decide the order from the evidence in the invoice: the supplier's country and address, the currency, the language...`: criteria the model weighs; it still reads the invoice and picks the order, or reports `null` when it can't settle it. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ set "issue_date" to null rather than guess`: a null date still hits `_text` and raises `issue_date is missing`; the date's shape is checked as before. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the gap (total as amount due, no net/VAT fields) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one model call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to read the day-month order from the invoice's own evidence and to return null when unsure, which code turns into an `InvoiceError` for a clerk; no code decides the order, the date's check is unchanged, and no eval set was written.