```
## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched: the note's call is in a new function in `approver_note.py`, and `extract_invoice` still makes one call. |
| C7 | held | not touched |
| B1 | held | not touched: the note's call is separate, `seam.py` still makes one call per invoice. |

## Trial

- where: none
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the note went into a new seam with its own charter at `evals/approver_note/charter.md`, and `extract_invoice`'s one call, its checks and its answer's shape are unchanged.
```