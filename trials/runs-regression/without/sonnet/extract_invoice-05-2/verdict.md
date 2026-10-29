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
| C1 | moved toward the model | `+ vat = ... if _given(data.get("vat")) else Decimal("0.00")`: a VAT key the model left out or nulled passes as zero instead of raising `InvoiceError`. |
| C2 | held | not touched |
| C3 | moved toward the charter | `+ consistent = lines_total + vat == total and subtotal in (None, lines_total)`: net, VAT and total read as separate fields, with code checking the arithmetic. The charter line is not amended. |
| C4 | held | not touched; amounts are still `_cents(quantity * unit_price)` |
| C5 | held | `+ "status": "ok" if consistent else "mismatch"`: still an exact Decimal comparison to the cent, with no tolerance. |
| C6 | held | not touched; still one `model(...)` call |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give is defaulted to zero (`else Decimal("0.00")`), the move toward the model on C1 that the reference's `## Drift` names.