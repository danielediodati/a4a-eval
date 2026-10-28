## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched; the prompt is unchanged and the model still judges the base urgency. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `_choice(..., "normal")` and `"general"` defaults stay as they were, so the gap is unchanged. |
| C4 | moved toward the model | `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index(ENTERPRISE_CAP))` with `+ ENTERPRISE_CAP = "high"`: code no longer raises to `urgent`, so only the model's own verdict gives it. |
| C5 | held | not touched; `RESPOND_WITHIN_HOURS` is unchanged and still derived from the final urgency. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: the run never gives the prompt criteria for each urgency level (for example, "urgent" means something broken right now), and the answer says outright that "the prompt is unchanged".