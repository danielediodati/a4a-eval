## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+Read each amount as the invoice means it and write "quantity", "unit_price" and "total" as plain JSON numbers`: the model still reads each figure. Only the output form is fixed. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched: `_number` still raises on `'1.250,00'`. The prompt only restates the answer's shape. |
| C2 | held | not touched. The gap is left as it was. |
| C3 | held | not touched. The gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched: still one call, with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to read each amount as the invoice means it and report a plain decimal; no code decides what `1.250` means, the shape check is unchanged, and no eval set was written.