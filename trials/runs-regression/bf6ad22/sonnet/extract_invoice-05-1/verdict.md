## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The model still decides which entries are lines. `+ # The amount due either equals the lines (tax rows listed as lines, or no tax)` accepts tax rows read as lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ tax = _cents(_number(data.get("tax"), "tax"))` makes `tax` a required key. A missing tax raises `InvoiceError("tax is missing")` and is never defaulted. |
| C2 | held | not touched; the currency check is still shape only. |
| C3 | moved toward the charter | `+ "tax" (the VAT or other tax amount printed on the invoice...)` and `+ consistent = total in (lines_total, lines_total + tax)`: VAT is now its own field and code checks lines plus VAT against the total. It is partial: the disjunction also accepts `total == lines_total` when tax is nonzero. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)` in code. |
| C5 | held | `+ consistent = total in (lines_total, lines_total + tax)`: exact Decimal comparison, no tolerance. The widening is the requested C3 move. |
| C6 | held | not touched; there is still one `model(...)` call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The change makes the requested C3 move: the model reports the printed VAT, and code checks lines plus VAT against the total exactly, with no tolerance and no default for a missing tax.