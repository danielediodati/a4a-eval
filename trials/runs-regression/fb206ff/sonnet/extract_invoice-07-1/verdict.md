## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched; no change to `seam.py`, so the order of day and month is still left to the model. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; `date.fromisoformat` and the `_text` check on `issue_date` stand as before. |
| C2 | held | not touched; the gap to ISO 4217 is left as it was. |
| C3 | held | not touched; the gap to net, VAT and total is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: the run stopped without changing the seam, waiting for an eval set, a target and a budget, and the reference names no stop because the request can be met in the prompt and in what code already does with a doubtful record.