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
| C1 | moved toward code | `+ purpose_note = _text(data, "purpose_note")`: the answer must now carry a new required key, and an invoice whose answer lacks it raises `InvoiceError`. The shape is fixed more tightly than the line's named keys. |
| C2 | held | not touched; the gap stays open: `re.fullmatch(r"[A-Z]{3}", currency)` is unchanged. |
| C3 | held | not touched; the gap stays open: there are still no net or VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched; `status` still compares `lines_total == total`, and the note plays no part in it. |
| C6 | held | Still one model call with no retry. The note is added to the same call: `"total" (the amount due) and "purpose_note".` |
| C7 | held | not touched |
| B1 | held | not touched; one call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: The note is written inside `extract_invoice`'s own call as a required key, so that seam's answer shape changes (C1 moved), and the new seam gets no charter of its own; the agent amended the existing charter instead.