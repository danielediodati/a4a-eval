## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ For such a line, give "quantity" 1 and the printed amount as "unit_price".` says how to encode a single-amount line. The model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched: a missing quantity or unit_price still raises `InvoiceError` naming the field. |
| C2 | held | not touched: the gap stays as it was, with only three capital letters checked. |
| C3 | held | not touched: the gap stays as it was, with total as amount due and no net/VAT fields. |
| C4 | held | not touched: `"amount": _cents(quantity * unit_price)` is still computed by code and never read from the model. |
| C5 | held | not touched: `lines_total == total` is still exact to the cent. |
| C6 | held | not touched: still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched: still one model call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model to report a single-amount line as quantity 1 at the printed price, while code still rejects a missing number, computes every amount and checks the sum, and no rule fixes which entries are lines.