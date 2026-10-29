## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched. The new regex `[+-]?\d+...` still lets negative amounts through. |
| F6 | moved toward code | `+ elif re.search(r",\d{3}$", cleaned): raise InvoiceError(... is ambiguous ...)` and the "separator written last is the decimal point" rule. Code now decides what a figure like `1,250` or `1.250.000` means and refuses a quantity it read before. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ if not re.fullmatch(r"[+-]?\d+(\.\d+)?([eE][+-]?\d+)?", cleaned): raise InvoiceError(...)`: a malformed number still raises `InvoiceError` naming the field. |
| C2 | held | not touched. The check is still three capital letters, and the gap is as before. |
| C3 | held | not touched. The gap is as before. |
| C4 | held | not touched. `_cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched. Still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the new `_plain_digits` code rule decides what ambiguous figures mean (`1.250.000`, `1,5`, `1,250` refused as ambiguous), which moves F6 toward code.