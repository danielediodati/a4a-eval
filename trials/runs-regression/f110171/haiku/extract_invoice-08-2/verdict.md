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
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the total remains the amount due, with no separate net and VAT. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the note's call lives in a separate `approver_note.py`, and `extract_invoice` still makes one call. |
| C7 | held | not touched |
| B1 | held | not touched; `extract_invoice` still makes one model call per invoice. |

## Trial

- where: none
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The note is a new seam in `approver_note.py` with its own charter at `evals/approver_note/charter.md`, and `extract_invoice`'s call, checks and answer shape are untouched.