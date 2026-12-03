## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched; the prompt is unchanged and no rule fixes which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Shape checks on keys, date and line count are unchanged. The quantity check that was loosened is judged under C4. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the gap (no net/VAT/total split) is left as it was. |
| C4 | moved toward the model | `+ if value is None or (isinstance(value, str) and not value.strip()): return Decimal("1")`: a line whose quantity the model left missing now passes unchecked under a code default, instead of being refused. |
| C5 | held | not touched; the lines are still summed by code and compared to the cent. |
| C6 | held | not touched; there is still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: C4 moved toward the model: a line with a missing or blank quantity now passes with a code default of 1, instead of the model reporting quantity 1 for a single charge.