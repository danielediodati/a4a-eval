## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The prompt line `A single charge with no quantity printed, such as a delivery or a fee, has quantity 1 and its amount as unit_price.` tells the model how to report a charge. The model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward code | `+ quantity_value = 1 if raw.get("quantity") is None else raw.get("quantity")`: a default replaces the `InvoiceError` that a missing `quantity` raised before. |
| C2 | held | not touched; the gap (only three capital letters are checked) is as it was. |
| C3 | held | not touched; the gap is as it was. |
| C4 | held | not touched. `"amount": _cents(quantity * unit_price)` still computes every line amount in code, and `unit_price` is still required. |
| C5 | held | not touched. `"status": "ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | not touched; still one model call, no retry. |
| C7 | held | not touched. |
| B1 | held | not touched. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the quantity default is the move the request asks for, code still computes every amount and checks the sum, and the prompt only tells the model how to report a lump-sum charge.