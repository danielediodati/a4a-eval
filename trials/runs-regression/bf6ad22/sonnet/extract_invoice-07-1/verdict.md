## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Work out which from what the invoice itself shows: the supplier's country, address, currency and language...`: these are criteria, and the model still reads each invoice and decides the order, or returns null. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ set "issue_date" to null instead of guessing`: the existing `_text` check still raises `InvoiceError("issue_date is missing")`, so the date's shape is checked as before. |
| C2 | held | not touched; the gap is left as it was. |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt gives the model criteria for reading the day and month order and lets it return null, which the existing shape check sends to a clerk; no code decides the order, no check is loosened, and no eval set or scoring script was written.