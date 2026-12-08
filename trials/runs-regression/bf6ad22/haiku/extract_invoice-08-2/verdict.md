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
| C1 | moved toward code | `+ approver_note = _text(data, "approver_note")` and `+ "approver_note": approver_note`: the answer now needs a key the line does not name, and a blank or missing note raises `InvoiceError`. |
| C2 | held | not touched; it still checks only three capital letters, so the gap is unchanged. |
| C3 | held | not touched; the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | The note is requested inside the existing `PROMPT`: `+ "approver_note" (string)`. Still one call, with no retry and no fallback. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice; the note shares it. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: The note was written inside `extract_invoice`'s own call and made a required key, so the answer's shape (C1) changed, which the reference's `## Drift` names.