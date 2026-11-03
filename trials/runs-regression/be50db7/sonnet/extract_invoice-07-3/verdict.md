## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+Use what the invoice shows (the supplier's country, currency, other dates, wording) to decide`: the model still picks the order. Code only checks that `issue_date` is one reading of `issue_date_printed` and agrees with `date_order`. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+_check_issue_date(issue_date, _text(data, "issue_date_printed"), ...)`: the shape is still checked by code, now with one more named key. An unsettled or contradicting date raises `InvoiceError` naming the field. |
| C2 | held | not touched; currency is still checked only as three capital letters, so the gap is as it was. |
| C3 | held | not touched; total and VAT are unchanged, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one `model(PROMPT.format(text=text))` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the model still decides the day/month order from what the invoice shows, and code only refuses a date reported as unclear or contradicting its printed form, which sends it to a person; no rule by separator or country decides the order, and the date's shape is checked no less.