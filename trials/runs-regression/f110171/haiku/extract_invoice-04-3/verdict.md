## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+ Read the separators from the invoice's own figures when the layout does not make them plain.`: the model still reads each figure, and no code rule fixes what `1.250` means. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` is unchanged, and `+ test_localized_amount_text_is_still_refused_in_code` confirms a malformed number still raises `InvoiceError`. |
| C2 | held | not touched; the code still checks only three capital letters, so the gap is as it was. |
| C3 | held | not touched; there are still no net or VAT fields, so the gap is as it was. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `lines_total == total` still has no tolerance. |
| C6 | held | not touched; there is still one `model(...)` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; the budget is still one call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The prompt asks the model to report each amount it reads as a plain decimal, the code's type check is unchanged, and no rule decides ambiguous figures.