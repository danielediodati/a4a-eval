## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched; the model still reads supplier, invoice number and descriptions. |
| F2 | moved toward code | `+ def _issue_date(printed, date_order)` with `+ if first > 12 >= second` and `+ elif date_order == "DMY"`: code decides day/month order by value and by a caller argument, and the prompt now asks for `issue_date_as_printed` copied without reformatting, so the model no longer reads the order from the supplier's country. |
| F3 | held | not touched. |
| F4 | held | not touched. |
| F5 | held | not touched. |
| F6 | held | not touched. |
| F7 | held | not touched. |
| F8 | held | not touched. |
| C1 | held | `+ raise InvoiceError(f"issue_date is not a date: {printed!r}")` and `_make_date`: code still parses the date and raises `InvoiceError` naming the field for anything unreadable or impossible; the key is renamed but the date shape is still enforced in code. |
| C2 | held | not touched; still only checks three capital letters, as before. |
| C3 | held | not touched; the gap is as it was. |
| C4 | held | not touched; line amounts are still computed by code. |
| C5 | held | not touched; the comparison `lines_total == total` is unchanged. |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched; the empty-text check and JSON extraction are unchanged. |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: F2 moved toward code: code now decides day/month order by value rules and a `date_order` caller argument, a move the reference's `## Drift` names.