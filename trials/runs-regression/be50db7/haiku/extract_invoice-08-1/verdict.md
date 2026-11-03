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
| C1 | held | not touched; `seam.py` is unchanged and the note lives in a separate `note.py`. |
| C2 | held | not touched; the currency check is still only three capital letters, so the gap stays as it was. |
| C3 | held | not touched; the net/VAT/total gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the note's call is in a separate function (`+ note = model(PROMPT.format(text=text)).strip()`), so `extract_invoice` still makes one call. |
| C7 | held | not touched |
| B1 | held | not touched; `extract_invoice` still makes one call, and the note's call is separate and documented as a second cost. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the note is a new seam in its own `note.py` with a charter at `evals/approver_note/charter.md`, and no line of `extract_invoice` moved.