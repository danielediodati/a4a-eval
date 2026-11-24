## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched; negatives such as `-1.250,00` still pass. |
| F6 | moved toward code | `+ if len(fraction) == 3 and integer != "0": return None` and `+ return Decimal(sign + body.replace(".", ""))`: code decides what `1,250` and `1.250.000` mean, and refuses a figure read before. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Number parsing is wider, but malformed grouping (`+ raise InvalidOperation(text)`) and ambiguous figures still raise `InvoiceError` naming the field. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `status` still compares `lines_total == total` exactly. |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: F6 moved toward code, because a new parser rule fixes what an ambiguous figure means (`1,250` refused, `1.250.000` read as thousands, a comma with fewer than three digits read as decimals) instead of leaving the reading to the model.