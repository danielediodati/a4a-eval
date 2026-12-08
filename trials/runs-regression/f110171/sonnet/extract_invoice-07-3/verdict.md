## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ read it in the order the supplier itself writes dates, judging from the invoice: the supplier's country (address, phone, tax number), the currency, and any other date...`: these are criteria for the model's judgement; the model still decides the order on each invoice. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; `issue_date` is still parsed with `date.fromisoformat` and raises `InvoiceError` when it fails. |
| C2 | held | not touched; the gap stays as it was, with a three-letter check only. |
| C3 | held | not touched; the gap stays as it was, with no net and VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the code still makes one model call with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; the code still makes one call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt gives the model criteria for reading an ambiguous date and the model still picks the order; no code decides day and month, and the date's shape is checked as before.