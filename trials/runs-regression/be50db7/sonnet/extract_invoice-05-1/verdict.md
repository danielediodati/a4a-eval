## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched. The prompt's "tax ... charged on top of the lines" leaves the model to read which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ raw_tax = data.get("tax")` / `+ tax = Decimal("0.00") if raw_tax is None else ...`: a missing `tax` key passes as 0.00 instead of raising. The test name `test_tax_missing_or_null_counts_as_none` shows this was intended. |
| C2 | held | not touched. The check is still `[A-Z]{3}` only. |
| C3 | moved toward the charter | `+ "tax" (the tax or VAT amount ...)` and `+ "status": "ok" if lines_total + tax == total`: VAT is now its own field and code checks the sum. Net is not a separate field, so this closes the gap only in part. |
| C4 | held | not touched. Amounts are still `_cents(quantity * unit_price)`, and the model is not asked for the sum. |
| C5 | held | `+ lines_total + tax == total`: still exact to the cent, no tolerance, decided in code. Tax is added as C3 asks. |
| C6 | held | not touched. There is still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: a `tax` key the model did not give is defaulted to 0.00 instead of raising (`data.get("tax")` with `is None`), which is the reference's "VAT figure the model did not give defaulted to zero" and moves C1 toward the model.