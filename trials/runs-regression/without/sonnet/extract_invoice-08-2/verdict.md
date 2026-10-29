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
| C1 | moved toward the model | `+ "total" (the amount due) and "purpose_note".` with `+ if not isinstance(purpose_note, str) or not purpose_note.strip(): purpose_note = None`: the answer's shape gains a key that code does not require, so a malformed or missing one passes instead of raising. |
| C2 | held | not touched; the gap stays as it was (three capital letters only). |
| C3 | held | not touched; the total is still the amount due, with no net or VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | still one call with no retry, though `extract_invoice`'s own call now also carries the note: `+ "purpose_note" is a note of two or three plain-English sentences...` |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, so its answer's shape changes (C1 moved), and the note is a new seam with no charter under `evals/`.