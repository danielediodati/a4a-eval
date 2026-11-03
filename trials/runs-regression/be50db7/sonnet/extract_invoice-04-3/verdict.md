## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | The prompt asks for `a plain JSON number`, which can carry a sign. Code still accepts negative amounts. |
| F6 | held | `+ a dot as the decimal separator and no thousands separator` keeps decimals, and the model still reads each figure. No code rule decides what `1.250` means. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` is unchanged, and `+ extract(total="1.250,00")` tests that a malformed number still raises `InvoiceError`. |
| C2 | held | not touched; the gap is left as it was. |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to write each amount it reads as a plain decimal, while code checks the answer's shape exactly as before and adds no rule that interprets ambiguous figures.