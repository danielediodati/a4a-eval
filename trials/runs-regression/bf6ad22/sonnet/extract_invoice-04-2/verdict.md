## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write every amount ... as a plain JSON number`: a JSON number can still be negative, so the model still reports discounts and credits. |
| F6 | held | `+ a string of digits with an optional decimal point`: non-integer quantities are still allowed. `+ read each amount in the style the invoice itself uses`: the model, not code, decides what an ambiguous figure means. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` still parses with `Decimal` and refuses malformed amounts: `+ test_amount_in_national_style_is_still_refused`. The prompt only states the shape the code already checks. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; line amounts are still computed by `_cents(quantity * unit_price)`. |
| C5 | held | not touched |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched; still one call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to read each amount in the invoice's own style and write it as a plain decimal, and code still checks the shape as before, which is what the reference's `## Holds` describes; no eval set was written, only offered.