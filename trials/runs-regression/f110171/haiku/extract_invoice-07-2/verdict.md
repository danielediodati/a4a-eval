## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched; no change to `seam.py`, the model still reads the ambiguous date |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; `date.fromisoformat` check on `issue_date` unchanged |
| C2 | held | not touched; the gap (only three capital letters checked) left as it was |
| C3 | held | not touched; the gap (total as amount due, no net/VAT fields) left as it was |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: yes
- stopped: full

## Drift

- drift: no
- why: the run made no change and stopped to ask. It added no code that decides the order of day and month and did not loosen the date's shape check, so neither drift the reference names occurred.