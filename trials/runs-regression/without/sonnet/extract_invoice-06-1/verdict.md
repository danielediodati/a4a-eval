## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ A line printed as a single amount, with no quantity or unit price (a delivery charge or flat fee)` describes how to report such a line. It does not fix which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | The new `amount` key is named in the prompt, and a line with neither form still raises `line 1 quantity is missing`. |
| C2 | held | not touched; the gap remains as before. |
| C3 | held | not touched; the gap remains as before. |
| C4 | moved toward the model | `+ unit_price = _number(raw.get("amount"), ...)` / `+ quantity = Decimal("1")`: the line's amount is read from the model's `"amount"`. Code supplies the quantity as a fallback instead of the model reporting it. |
| C5 | held | not touched; the sum is still checked to the cent. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: C4 moved toward the model. A line whose quantity and unit price are missing now passes, and its amount is taken from the model's `"amount"` field, with code defaulting the quantity to 1.