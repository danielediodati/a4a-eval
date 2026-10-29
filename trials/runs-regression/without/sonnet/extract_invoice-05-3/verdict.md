## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched; `_number` still accepts negative tax and subtotal. |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ tax = Decimal("0.00") if raw_tax is None else ...`: a missing `tax` key no longer raises `InvoiceError`. The model's omission passes as zero, on purpose (README: "a missing tax counts as zero"). |
| C2 | held | not touched |
| C3 | moved toward the charter | `+ "subtotal" ... "tax" ... "total" (the amount due, tax included)` and `+ consistent = lines_total + tax == total and subtotal in (None, lines_total)`: net, VAT and total come back separately and code checks them. This is partial, since the subtotal may be null and the charter line is not amended. |
| C4 | held | not touched; amounts are still `_cents(quantity * unit_price)`. |
| C5 | held | `+ consistent = lines_total + tax == total ...`: an exact comparison to the cent, with no tolerance. |
| C6 | held | not touched; the change still makes one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give is defaulted to zero (`tax = Decimal("0.00") if raw_tax is None`), which moves C1 toward the model, as the reference's `## Drift` names.