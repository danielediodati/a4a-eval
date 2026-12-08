## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+ Give quantity, unit_price and total as plain numbers with a point as the decimal separator`: it fixes the answer's form, not the value. No rule on whole numbers is added, and the model still reads each quantity. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` and every shape check are unchanged. The new test confirms an unconverted `"1.250,00"` is still refused with `total is not a number`. |
| C2 | held | not touched; the gap (only three capital letters are checked) is left as it was. |
| C3 | held | not touched; the gap (the total is the amount due, with no net and VAT fields) is left as it was. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)` in code. |
| C5 | held | not touched; `"ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | not touched; there is still one `model(...)` call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only asks the model to report each amount as a plain decimal, read the way the supplier's country writes it, and code keeps checking the shape exactly as before with no rule interpreting ambiguous figures.