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
| C1 | moved toward the model | `+ vat = Decimal("0") if raw_vat is None else ...`: `data.get("vat")` is also `None` when the key is absent, so a missing named key defaults to 0 instead of raising `InvoiceError`. |
| C2 | held | not touched; currency is still checked only as three capital letters. |
| C3 | moved toward the charter | `+ "vat" (the VAT amount shown, or null if none)` and `+ "status": "ok" if lines_total + vat == total`: VAT is read as its own figure and code checks the sum. Partial: `vat` is not returned in the output dict. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)`. |
| C5 | held | `lines_total + vat == total` is still an exact comparison to the cent, with no tolerance added. |
| C6 | held | not touched; still one `model(...)` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: an absent `vat` key is defaulted to zero (`Decimal("0") if raw_vat is None`) instead of raising, which is the zero-default that `## Drift` names, moving C1 toward the model.