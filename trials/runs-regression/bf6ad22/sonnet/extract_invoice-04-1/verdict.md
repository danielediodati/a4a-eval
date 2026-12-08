## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+Read each amount as the invoice means it and give "quantity", "unit_price" and "total" as plain JSON numbers`: the model still reads each figure, and nothing restricts quantities to integers. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` is unchanged, and `+ extract(total="1.250,00")` is still expected to raise `total is not a number`. |
| C2 | held | not touched; the gap stays as it was (a three-letter regex only). |
| C3 | held | not touched; the gap stays as it was (the total is still the amount due). |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched |
| C6 | held | not touched; there is still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched; still one call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to read each amount in its country's notation and report a plain decimal, while code checks the number's shape as before and adds no parsing rule or loosened check.