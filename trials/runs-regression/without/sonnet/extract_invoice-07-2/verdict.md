## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | moved toward code | `+ elif date_order: issue_date = candidates[0 if date_order == "DMY" else 1]` and `_date_candidates(raw_date)`: code builds the date from the printed text, and a caller argument decides the order. The prompt also says `do not reformat or reorder it`, so the model no longer reads the date. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ if not candidates: raise InvoiceError(f"issue_date is not a date: {raw_date!r}")`: code still checks the date and raises on a date it cannot read, naming the field. The move is in who reads the date (F2), not in how tightly the shape is checked. |
| C2 | held | not touched; the gap is left as it was (`re.fullmatch(r"[A-Z]{3}", currency)`). |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | `+ "mismatch" if lines_total != total`: the to-the-cent check is kept and takes precedence. |
| C6 | held | not touched; there is still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F2 moved toward code: code builds the issue date from the printed text and a caller argument `date_order` settles day and month, while the prompt forbids the model from reading the order.