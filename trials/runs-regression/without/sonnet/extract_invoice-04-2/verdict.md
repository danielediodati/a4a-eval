## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `"-1.250,00": "-1250.00"`: the sign is kept through `sign + ...`, so negative amounts still pass. |
| F6 | moved toward code | `+ if len(tail) == 3 and head != "0" and head != "": raise InvoiceError(f"{error} (ambiguous separator)")`: code now decides how written figures read and refuses quantities like `"1.250"` that loaded as 1.25 before. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ raise InvoiceError(error)` for malformed groupings: a number that cannot be read still raises an error naming the field. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched; there is still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `_plain_number` is a code rule that decides what separators in a figure mean and refuses ambiguous ones like `1.250`, including quantities it read before, which moves F6 toward code.