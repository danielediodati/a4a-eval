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
| C1 | moved toward the model | `data["subtotal"] ... if data.get("subtotal") is not None else total` and `... else Decimal("0.00")`: a missing `subtotal` or `vat` no longer raises `InvoiceError` naming the field. |
| C2 | held | not touched |
| C3 | moved toward the charter | `"status": "ok" if lines_total == subtotal and subtotal + vat == total`: net, VAT and total are now separate fields and code checks the arithmetic. The defaults (subtotal falls back to total, VAT to 0) leave the gap partly open. |
| C4 | held | `"amount": _cents(quantity * unit_price)` is unchanged, so line amounts are still computed by code. |
| C5 | held | `lines_total == subtotal and subtotal + vat == total` is still an exact comparison with no tolerance. |
| C6 | held | not touched; the prompt still makes a single `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give defaults to 0 (and the subtotal to the total) instead of raising, which loosens C1 toward the model.