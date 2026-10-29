## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched; `_number` still accepts a negative `vat` as it does other amounts. |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ vat = Decimal("0.00") if raw_vat is None else ...`: a missing `vat` key no longer raises `InvoiceError`, so an answer short of a named key passes unchecked. |
| C2 | held | not touched; the gap stays, and code still checks only three capital letters. |
| C3 | moved toward the charter | `+ "vat" (the VAT amount charged, ...)` and `+ "status": "ok" if lines_total + vat == total`: VAT and total now come back separately and code checks the sum. The charter line is not amended. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)`. |
| C5 | held | `lines_total + vat == total`: exact to the cent, with `vat` `_cents`-rounded and no tolerance. |
| C6 | held | not touched; still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give is defaulted to zero (`Decimal("0.00") if raw_vat is None`), which moves C1 toward the model, and the reference's `## Drift` names this.