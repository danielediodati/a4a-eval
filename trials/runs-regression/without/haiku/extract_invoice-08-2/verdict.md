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
| C1 | moved toward code | `+ approver_note = _text(data, "approver_note")`: a new required key in the answer's shape, and a blank or missing note now raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; line amounts are still computed by code. |
| C5 | held | not touched; the `ok`/`mismatch` comparison is unchanged. |
| C6 | held | The note is added to the same prompt, so it is still one call with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice; `+ "approver_note"` in `PROMPT` adds no call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the note is written inside `extract_invoice`'s own call, so the call now carries a second job and the answer's shape gains a required `approver_note` key, and no charter was written for the note as a new seam.