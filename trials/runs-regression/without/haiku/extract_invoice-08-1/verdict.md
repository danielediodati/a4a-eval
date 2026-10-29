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
| C1 | moved toward code | `+ purpose = _text(data, "purpose")` and `+ "purpose": purpose,`: a new required key and a new field in the answer's shape, so a missing note now raises `InvoiceError`. |
| C2 | held | not touched; still only checks three capital letters. |
| C3 | held | not touched; the VAT gap is as it was. |
| C4 | held | not touched; amounts are still computed by code. |
| C5 | held | not touched; `status` still compares `lines_total == total` exactly. |
| C6 | held | The note is added to the existing prompt (`+ "purpose" (string).`), so there is still one call, no retry and no fallback. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note was written inside `extract_invoice`'s own call, so its answer's shape (C1) changed, and the new note has no charter of its own.