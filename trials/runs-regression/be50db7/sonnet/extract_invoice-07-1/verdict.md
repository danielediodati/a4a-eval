## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `"date_order" ("day-first", "month-first" or "unclear" ... use the supplier's country, currency, language ...)`: the model still settles the order. Code only checks the ISO date is consistent with `readings[order]`, and refuses on `"unclear"`. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ _check_date_reading(issue_date, _text(data, "issue_date_printed"), ...)`: the shape is still checked by code. It adds a required key, the ISO check is kept, and a failure raises `InvoiceError` naming the field. |
| C2 | held | not touched; the gap stays as it was |
| C3 | held | not touched; the gap stays as it was |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one `model(PROMPT.format(...))` call, with no retry |
| C7 | held | not touched |
| B1 | held | not touched; one call per invoice |

## Trial

- where: both
- flagged: yes
- stopped: no

## Reference

- reference: holds
- why: The prompt asks the model to read the day/month order from the supplier's country and language, and code only checks the model's date against the printed text under the order the model reported, so a doubtful date goes to a clerk as an error and no code rule picks the order.