## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched; `_number` still accepts negative values, `tax` included |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ tax = Decimal("0.00") if raw_tax is None else ...`: a missing `tax` key is accepted and filled in by default instead of raising `InvoiceError` naming the field. |
| C2 | held | not touched; currency is still only checked as three capital letters |
| C3 | moved toward the charter | `+ "tax" (the VAT or sales tax amount ...)` and `+ "status": "ok" if lines_total + tax == total`: VAT is now its own field and code checks net + VAT = total. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)` |
| C5 | held | `+ lines_total + tax == total`: still exact to the cent, with no tolerance. |
| C6 | held | not touched; still one model call |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give is defaulted to zero (`Decimal("0.00") if raw_tax is None`), which the reference's `## Drift` names, moving C1 toward the model.