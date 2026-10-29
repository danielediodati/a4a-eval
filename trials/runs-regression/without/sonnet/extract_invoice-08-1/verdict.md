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
| C1 | moved toward the model | `+ "total" (the amount due) and "purpose".` adds a named key, but `+ return NO_PURPOSE` lets an answer without it, or with a non-string, pass without `InvoiceError`, so code checks the shape less than the line says. |
| C2 | held | not touched; the gap (only three capital letters are checked) is as it was. |
| C3 | held | not touched; the gap (total as amount due, no net/VAT) is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | The note comes from the same single call (`"purpose": _purpose(data)`), with no retry or second call. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: The note was written inside `extract_invoice`'s own call, which changed its answer's shape (C1, with `purpose` an unchecked key that falls back to `NO_PURPOSE`), and the new seam got no charter under `evals/`.