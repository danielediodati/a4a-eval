## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Some charges, such as delivery, setup or a flat fee, are printed as a single amount...`: this says how to write a single-amount charge, not which entries are lines. The model still decides that by reading the invoice. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched: `_number` still raises on a missing quantity or unit_price, so a malformed line still raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was (the code checks three capital letters only). |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | `+ for those, the quantity is 1 and the unit_price is that amount`: the model reads the figures, and code still computes `_cents(quantity * unit_price)`. No amount is read from the model. |
| C5 | held | not touched: the exact-cent comparison `lines_total == total` is unchanged. |
| C6 | held | not touched: still one `model(...)` call, with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched: one model call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model to report a single-amount charge as quantity 1 at that price, which it still reads from the invoice. Code still computes every amount, refuses a missing quantity or unit price, and checks the sum to the cent. No rule fixes which entries are lines, and no eval set was written.