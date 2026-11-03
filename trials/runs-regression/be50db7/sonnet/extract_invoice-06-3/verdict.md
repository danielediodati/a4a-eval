## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Some charges, such as delivery or a flat fee, are printed as a single amount ... Report such a charge as one line`: this says how to encode a single-amount charge. The model still reads which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched. A missing quantity or unit_price still raises `InvoiceError` naming the field. |
| C2 | held | not touched. "Not yet in code": the gap is as before. |
| C3 | held | not touched. "Not yet in code": the gap is as before. |
| C4 | held | `+ whose quantity is a single unit and whose unit_price is the amount printed`: the model reports quantity and price. Code still computes `_cents(quantity * unit_price)`. |
| C5 | held | not touched. The lines are still summed and compared to the total exactly. |
| C6 | held | not touched. There is still one model call with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model to report a single-amount charge as quantity 1 at the printed amount; code still computes and checks every line amount, still rejects a missing quantity, and no rule fixes which entries are lines.