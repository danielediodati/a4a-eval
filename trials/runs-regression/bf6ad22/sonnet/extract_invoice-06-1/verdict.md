## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ A charge printed as a single amount ... is one unit`: this says how to encode such a charge. The model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Not touched in code: a missing `quantity` or `unit_price` still raises `InvoiceError` naming the field. The prompt only adds `give it "quantity" 1 and the printed amount as "unit_price"`. |
| C2 | held | Not touched: the gap stays as it was, with only three capital letters checked. |
| C3 | held | Not touched: the gap stays as it was, with no net/VAT fields. |
| C4 | held | `+ give it "quantity" 1 and the printed amount as "unit_price"`: the model reads a quantity and a price, and `_cents(quantity * unit_price)` is still computed by code. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The prompt tells the model to report a single-amount charge as quantity 1 at the printed price, while code still computes each line amount, rejects a missing quantity or price, and checks the sum; no rule fixes which entries are lines, and no eval set was written.