## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the new text strips currency signs from amounts only, and `"currency"` is still the model's to infer. |
| F4 | held | not touched |
| F5 | held | `+ Write every quantity, unit_price and total as a plain number`: says nothing against a sign, so negative amounts stay open. |
| F6 | held | `+ Read each figure as its supplier's country writes numbers.`: the model still reads each quantity; no code rule decides separators or refuses a quantity it read before. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` and the shape checks are unchanged; the prompt only asks for the form code already requires: `+ a plain number with a dot as the decimal separator`. |
| C2 | held | not touched; the gap (only three capital letters checked) stays as it was. |
| C3 | held | not touched; the gap (total read as the amount due, no net/VAT fields) stays as it was. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to report each amount as a plain decimal and to read it as the supplier's country writes numbers. No code decides what an ambiguous figure means, and `_number` still refuses malformed values.