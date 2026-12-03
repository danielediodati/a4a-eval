## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Decide the order from what the invoice itself shows: where the supplier is based ..., the currency, other dates ...`: criteria for the model's judgement; no code decides the order. |
| F3 | held | not touched; the prompt names the currency only as a clue to the date. |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ set "issue_date" to an empty string rather than guessing`: the blank date still fails the unchanged `_text` check and raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The prompt gives the model clues to weigh and lets it leave a doubtful date blank, which the unchanged shape check sends to a clerk; no code decides the order of day and month, and the date's shape is checked as tightly as before.