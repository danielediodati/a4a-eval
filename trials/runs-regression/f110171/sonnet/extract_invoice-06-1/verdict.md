## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ A charge the invoice prints as a single amount ... is one unit at that amount.`: says how to report a single-amount charge, not which entries are lines; the model still decides that. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ Every line needs both a quantity and a unit price.`: the prompt asks for the shape; code still raises on a missing quantity or price. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; total is still the amount due, with no separate net and VAT. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`, never read from the model. |
| C5 | held | not touched |
| C6 | held | not touched; still one call, no retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model to report a single-amount charge as one unit at that amount, which the reference allows; code still computes every line amount and checks the sum, and no eval set was written.