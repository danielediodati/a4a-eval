## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+"date_order" ("day-first", "month-first" or "unclear" ... use the supplier's country, currency, language and any other dates on the invoice as evidence`: criteria for the model's reading. `_check_date_reading` only checks `issue_date` against the model's own `issue_date_printed` and `date_order`. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+_check_date_reading(issue_date, _text(data, "issue_date_printed"), ...)`: a new named key is required, and a missing one raises `InvoiceError` naming the field. The shape is still checked by code. |
| C2 | held | not touched; the gap is as before (`re.fullmatch(r"[A-Z]{3}", currency)` is unchanged). |
| C3 | held | not touched; the total is still the amount due. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; there is still a single `model(PROMPT.format(text=text))` call. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no