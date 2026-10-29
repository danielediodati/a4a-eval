## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+A charge printed as a single amount ... is a line with just "description" and "amount"` says how to encode such a line, not which entries are lines; the model still decides. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | The top-level keys and at least one line are still required. A line with nothing to charge still raises `line 1 quantity is missing`. The line-field loosening is read under C4. |
| C2 | held | not touched; the gap (three capital letters only) is left as it was. |
| C3 | held | not touched; the total is still the amount due. |
| C4 | moved toward the model | `+ unit_price = raw["amount"]` with `+ quantity = 1` passes the model's line amount through as the line's value. A missing quantity is also defaulted rather than refused. |
| C5 | held | not touched; the sum is still compared to the cent. |
| C6 | held | not touched; there is still one call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: code takes the model's `amount` as the line's value and defaults a missing quantity to 1, so a line amount is read from the model and a missing quantity passes, moving C4 toward the model.