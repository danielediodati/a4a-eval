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
| C1 | held | not touched; `extract_invoice`'s answer shape is unchanged, and the note lives in the new `approver_note.py`. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the gap (no net/VAT split) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the note's call is a separate function, `+ def approver_note(text, model):`, not a second call inside `extract_invoice`. |
| C7 | held | not touched |
| B1 | held | not touched; `extract_invoice` still makes one call, and the note's call is budgeted in its own charter. |

## Trial

- where: none
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The note is written by a separate function with its own charter at `evals/approver_note/charter.md`, which the answer names as a new seam, and every line of `extract_invoice` held.