## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+When the printed date is numeric and could be day/month or month/day ... decide using the evidence on the invoice`: criteria only, the model still picks the reading. `_date_check` flags doubt but never sets `issue_date`. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ date_text = _text(data, "issue_date_text")` adds a required key that still raises `InvoiceError` naming the field. The `issue_date` ISO check is unchanged. |
| C2 | held | not touched; the code still checks only `[A-Z]{3}`, a gap the change neither closes nor widens. |
| C3 | held | not touched; the code still has no separate net and VAT fields, a gap the change neither closes nor widens. |
| C4 | held | not touched |
| C5 | held | not touched; `"status": "ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | not touched; still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The model still chooses the day/month reading from the evidence on the invoice, and code only adds a doubt flag beside it, so no rule decides the order and the date's shape is checked no less.