## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | `+ Write every quantity, unit_price and total as a plain JSON number ... with a point as the decimal separator`: this fixes the answer's form only. The model still reads each figure; no code rule decides what an ambiguous figure means. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` is unchanged. `+ def test_continental_notation_left_in_the_answer_is_still_refused` confirms that a malformed number still raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was (only three capital letters are checked). |
| C3 | held | not touched; the gap stays as it was (the total is still the amount due, with no net or VAT fields). |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the seam still makes one model call with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; the budget is still one call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to report each amount it reads as a plain decimal, and code still refuses malformed numbers, so no code rule interprets `1.250,00` and no shape check is loosened.