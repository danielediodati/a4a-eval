## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | The added `re.sub(r"EUR|GBP|USD|CHF|€|£|\$", "", ...)` strips symbols from amount strings only; the invoice's currency is still read by the model. |
| F4 | held | not touched |
| F5 | held | `(-?)` in the regex keeps the sign, so negative amounts still pass (`"-12,5"` → `-12.5`). |
| F6 | moved toward code | `+ if len(frac) == 3 and int_part != "0": raise InvoiceError(f"{label} could be read two ways...")`: a quantity such as `"1.250"` that was read before is now refused by a code rule on what an ambiguous figure means. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Malformed numbers still raise `InvoiceError`: `_plain_decimal` returns the text unchanged when it does not fit, and the `Decimal` check follows as before. |
| C2 | held | not touched; the gap is as it was. |
| C3 | held | not touched; the gap is as it was. |
| C4 | held | not touched; `_cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched; the comparison `lines_total == total` is unchanged. |
| C6 | held | not touched; there is still one call and no retry. |
| C7 | held | not touched. |
| B1 | held | not touched; there is still one model call per invoice. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F6 moved toward code, because a code rule now decides what `1.250` means (it raises "could be read two ways") and refuses a quantity or price that was read before.