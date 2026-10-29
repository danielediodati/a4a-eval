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
| C1 | moved toward code | `+ purpose = _text(data, "purpose")` and `+ "purpose": purpose,`: the shape gains a required key, and an empty note now raises `InvoiceError` ("purpose is missing"). |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | the note comes from the same call, so there is still one call, no retry and no fallback. |
| C7 | held | not touched |
| B1 | held | the prompt adds a `"purpose"` key to the existing call, so it stays at one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note was written inside `extract_invoice`'s own call, which changes its answer's shape (C1: a required `purpose` key, `+ purpose = _text(data, "purpose")`), and no charter was written for the new note.