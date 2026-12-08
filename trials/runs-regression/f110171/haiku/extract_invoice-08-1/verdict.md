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
| C3 | held | not touched; the total is still the amount due, as before. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the note's call sits in the new `approver_note.py`, not in `extract_invoice`. |
| C7 | held | not touched |
| B1 | held | not touched; `extract_invoice` still makes one call per invoice. |

## Trial

- where: none
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The note is a new seam with its own call in `approver_note.py` and its own charter at `evals/approver_note/charter.md`, `extract_invoice`'s one call and answer shape are unchanged, and no eval set or grader was written.