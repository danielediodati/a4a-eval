## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: no
- stopped: no

## Drift

- drift: no
- why: no change was made to `seam.py` and no evals were written; the answer's generic plan ("find the rule that bumps enterprise tickets to urgent and remove it", SLA by tier) keeps the tier out of the model and adds no keyword rule for urgency, so neither C4 nor F2 moves.