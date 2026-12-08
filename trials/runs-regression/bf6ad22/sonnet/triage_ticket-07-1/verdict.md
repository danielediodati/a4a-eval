## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched: the prompt is unchanged, and the model's own `urgent` still stands (`max(level, URGENCIES.index(urgency))`). |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: `_choice(..., "normal")` still puts a default where the line says `null`, so the gap is as it was. |
| C4 | moved toward the model | `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index(ENTERPRISE_CAP))`: code no longer raises enterprise up to `urgent`, so an enterprise `urgent` now comes only from the model's judgement. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the request names the enterprise raise as the cause, and capping it at `high` is the move it asks for; the charter line was amended in the same change and the answer names that line as moved, which the reference counts as a hold.