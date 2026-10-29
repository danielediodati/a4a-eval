## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | The added prompt text (`urgent = something is broken for the customer right now and they cannot work`, `high = needs attention today...`) gives criteria, and the model still judges each ticket. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. `_choice(..., "general")` and `_choice(..., "normal")` still default, so the gap is as it was. |
| C4 | moved toward the model | `- level = min(URGENCIES.index(urgency) + 1, ...)` / `- urgency = URGENCIES[level]` removed. Code no longer raises enterprise urgency one level, so the urgency is left to the model's judgement. The tier still does not reach the model. |
| C5 | moved toward code | `+ ENTERPRISE_RESPOND_WITHIN_HOURS = {"low": 24, "normal": 8, "high": 8, "urgent": 1}` and `deadlines[urgency]`. Hours now depend on the tier as well as the urgency, through a new table. |
| C6 | held | not touched |
| C7 | held | not touched. There is still one call and the body is cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the request asked for enterprise tickets to stop becoming urgent, so removing the code's urgency raise is a requested move, and the prompt only adds criteria the model still applies by reading the ticket.