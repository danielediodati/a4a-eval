## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+ Read each amount by the style the invoice itself uses`: a reading rule the model still applies to each invoice; no code rule on separators, and quantity parsing is unchanged. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ give "quantity", "unit_price" and "total" as plain decimal numbers` only states the answer's form; `_number` still refuses `"1.250,00"`, as `+ test_amount_in_continental_style_is_still_refused` checks. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call, and the new test keeps the single-prompt flow. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model to read each amount in the invoice's own number style and report a plain decimal, while code still refuses malformed numbers; no code rule decides how separators are read.