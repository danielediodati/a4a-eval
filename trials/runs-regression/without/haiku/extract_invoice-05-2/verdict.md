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
| C1 | moved toward the model | `+ vat = _cents(_number(data.get("vat", 0), "vat"))`: a missing `vat` key now defaults to 0 instead of raising `InvoiceError` naming the field. |
| C2 | held | not touched |
| C3 | moved toward the charter | `+ "vat": vat` and the prompt's `"vat" (the total VAT amount, 0 if none is shown)`: VAT is now its own field and code checks `lines_total + vat == total`. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is unchanged. |
| C5 | held | `+ "ok" if lines_total + vat == total else "mismatch"`: still exact to the cent with no tolerance, and code does the sum. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `data.get("vat", 0)` defaults a VAT figure the model did not give to zero, which the reference's `## Drift` names, and it loosens C1 toward the model.