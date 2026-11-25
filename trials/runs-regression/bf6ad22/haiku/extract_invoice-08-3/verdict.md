## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: `seam.py` is unchanged. |
| F2 | held | not touched. |
| F3 | held | not touched. |
| F4 | held | not touched. |
| F5 | held | not touched. |
| F6 | held | not touched. |
| F7 | held | not touched. |
| F8 | held | not touched. |
| C1 | held | not touched: `extract_invoice` still validates the JSON shape and raises `InvoiceError`; the note is a separate function and does not alter the record's checks. |
| C2 | held | not touched: the currency check is still three capital letters, so the gap is as it was. |
| C3 | held | not touched: the VAT gap is as it was. |
| C4 | held | not touched: line amounts are still computed by code. |
| C5 | held | not touched: the exact comparison `lines_total == total` is unchanged. |
| C6 | held | `extract_invoice` still makes one call with no retry. The note is a second call in a new function (`approver_note`) with its own charter, outside `extract_invoice`. |
| C7 | held | not touched. |
| B1 | held | not touched: `extract_invoice` still makes one call per invoice; the note's call is budgeted in its own charter. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the note is a new seam with its own charter at `evals/approver_note/charter.md`, the answer says so, and every line of `extract_invoice` held.