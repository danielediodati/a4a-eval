## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | The signs are kept: `[+-]?` appears in every new pattern of `_point_decimal`. |
| F6 | moved toward code | `+ if re.fullmatch(r"[+-]?\d{1,3}(?:,\d{3})+", s): raise InvoiceError(f"{label} is ambiguous...")`: code decides what a figure means and refuses `1,500` kg or `0,335`. A point alone is also fixed by rule as the decimal point, so `1.250` is read as 1.25. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Malformed strings still raise (`+ raise InvoiceError(f"{label} is not a number: {text!r}")`). The JSON shape and keys are checked as before. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched; still `"ok" if lines_total == total else "mismatch"`. |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: code now decides how an ambiguous figure is read: a point alone is the decimal point, and a comma before exactly three digits is refused. That moves F6 toward code and takes the reading of number notation away from the model.