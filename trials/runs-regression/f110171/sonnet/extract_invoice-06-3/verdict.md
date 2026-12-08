## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ A charge printed as a single amount ... is still an invoice line`: a reading criterion. The model still reads which entries are charges on each invoice. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Not touched. `_number` still raises when a line's quantity or unit_price is missing. |
| C2 | held | Not touched. The "Not yet in code" gap is left as it was: only three capital letters are checked. |
| C3 | held | Not touched. The "Not yet in code" gap is left as it was: no net/VAT fields. |
| C4 | held | `+ give it the quantity and unit_price that the invoice charges for it`: the model reads the values, and code still computes `_cents(quantity * unit_price)`. |
| C5 | held | Not touched. `"ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | Not touched. There is still one model call and no retry or fallback. |
| C7 | held | not touched |
| B1 | held | Not touched. The budget stays at one call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt only says single-amount charges count as lines and the model reads their quantity and price; code still computes every amount and checks the sum, and no eval set was written.