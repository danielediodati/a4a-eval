## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The prompt adds `A charge printed as a single amount, such as a delivery or a fee, has no quantity`. This tells the model how to report a charge it has already read as a line. No rule fixes which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | The top-level shape checks are unchanged: JSON object, named keys, `issue_date` format, at least one line. |
| C2 | held | not touched. It still checks only three capital letters, so the gap is unchanged. |
| C3 | held | not touched. The gap is unchanged. |
| C4 | moved toward the model | `+ if raw_quantity is None or (... not raw_quantity.strip()): quantity = Decimal("1")`: a line with no quantity now passes unchecked. Code computes the amount, but a quantity the model left out is no longer refused. |
| C5 | held | The comparison `lines_total == total` is not touched. |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: C4 moved toward the model, because a line whose quantity is missing now passes unchecked with a code default of 1, which the reference's `## Drift` names.