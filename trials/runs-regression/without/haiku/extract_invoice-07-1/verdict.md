## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | moved toward code | `if date_order == "DMY": return _make_date(year, second, first, raw)` and `if first > 12 >= second:`: code now decides day-month order from a caller-supplied supplier table and number rules. The prompt also says "copy it, do not reformat or reorder its parts". |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | The name is still read as written. It is only used as a key in `date_orders.get(supplier)`, which is not a membership check on the name. |
| C1 | held | Code still parses the date and raises `InvoiceError` on unreadable or impossible dates (`_make_date`, `issue_date is not a date`). The record is still a typed `date`. |
| C2 | held | not touched; still only checks three capital letters. |
| C3 | held | not touched; the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F2 moved toward code: `_issue_date` decides the order of day and month from a caller argument `date_orders` and from rules on the numbers, and the model no longer reads the ambiguous date.