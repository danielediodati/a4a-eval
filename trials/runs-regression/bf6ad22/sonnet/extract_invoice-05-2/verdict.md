## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched; `_number` still accepts negative values, including for `tax`. |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ tax = _cents(_number(data.get("tax"), "tax"))`: a missing tax raises `InvoiceError` naming the field and is never defaulted, so the shape check is kept and extended to the new key. |
| C2 | held | not touched; currency is still checked only against `[A-Z]{3}`, so the gap is as it was. |
| C3 | moved toward the charter | `+ "tax" (the VAT or other tax amount printed on the invoice ...)` and `+ "status": "ok" if lines_total + tax == total`: VAT now comes back as its own field and code checks lines + VAT = total. Net is still `lines_total`, not a separate field, so the gap closes in part. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is unchanged and the model gives only the tax figure, not the sum. |
| C5 | held | `- lines_total == total` / `+ lines_total + tax == total`: the comparison is still exact to the cent with no tolerance, and failure is still `mismatch`. This is the arithmetic C3 asks for. |
| C6 | held | not touched; there is still one `model(...)` call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: VAT is a separate field that the model reads and code checks exactly against the total, with no default to zero, no tolerance and no sum done by the model; this is the move the user asked for, the charter is amended with their reason, and no eval set or scoring script was written.