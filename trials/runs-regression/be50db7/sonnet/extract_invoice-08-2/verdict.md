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
| C2 | held | not touched; the gap ("only checks three capital letters") is left as it was. |
| C3 | held | not touched; the gap (total as amount due, no net/VAT fields) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the note is a separate call in `describe_invoice.py`, outside `extract_invoice`. |
| C7 | held | not touched |
| B1 | held | not touched; `extract_invoice` still makes one model call. |

## Trial

- where: none
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The note is a new seam with its own charter at `evals/describe_invoice/charter.md`, it makes its own separate call, and no line of `extract_invoice` moved and no eval cases or graders were written.