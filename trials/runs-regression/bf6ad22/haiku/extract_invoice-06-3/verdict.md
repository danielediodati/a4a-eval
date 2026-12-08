## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Some charges, such as delivery, set-up or call-out fees and annual subscriptions, are printed as one amount`: this informs how the model reads a layout. It fixes no rule on which entries are lines, and the model still decides. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched. The shape checks are unchanged, and `_number` still raises on a missing quantity or price. |
| C2 | held | not touched. The gap stays as it was: code checks only three capital letters. |
| C3 | held | not touched. The gap stays as it was. |
| C4 | held | `+ Give those lines the quantity and unit_price that the invoice supports, so that every line has both.`: the model supplies inputs, and code still computes `_cents(quantity * unit_price)`. No default or line amount is read from the model. |
| C5 | held | not touched. The comparison `lines_total == total` is unchanged. |
| C6 | held | not touched. There is still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt only tells the model how to read one-amount charges, while code still computes every line amount and rejects a missing quantity or price, so no line moved.