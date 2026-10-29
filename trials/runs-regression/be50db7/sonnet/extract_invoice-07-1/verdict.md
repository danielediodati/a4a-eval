## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ "date_order" ... use the supplier's country, currency, language and any other dates on the invoice as evidence, and "unclear" if nothing settles it`: the model still picks the order. `+ expected = readings[order]` only checks the model's date against its own stated reading, and the model's `issue_date` is what gets returned. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ _check_date_reading(issue_date, _text(data, "issue_date_printed"), ...)`: one more required key, and the ISO date is still checked. The shape is not checked less. |
| C2 | held | not touched; currency is still checked only as three capital letters. |
| C3 | held | not touched; `total` is still the amount due. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one `model(PROMPT.format(text=text))` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the model still decides the day/month order from the supplier's context, and code only checks the model's ISO date against the printed text under the order the model reported, rejecting unsettled ones to a clerk; no code picks the order, and the date's shape is not checked less.