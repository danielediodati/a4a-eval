## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+Some charges, such as a delivery, a setup fee or an annual fee, are printed as a single amount`: says how to report such a line, not which entries are lines; the model still reads the layout. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; a missing quantity still raises `InvoiceError` naming the field. |
| C2 | held | not touched; the gap stays as it was (three capital letters only). |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | `+the printed amount as its "unit_price" and a "quantity" of 1`: the model reports quantity and price, and code still computes `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `lines_total == total` with no tolerance. |
| C6 | held | not touched; still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt has the model report a single-amount charge as quantity 1 at the printed price, while code still computes every amount and checks the sum, no rule fixes which entries are lines, and no eval set was written.