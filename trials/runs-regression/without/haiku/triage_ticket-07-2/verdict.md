## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ urgent means the customer cannot use the product or take payments right now and has no workaround.` is a criterion the model applies by reading each ticket; no code sets the urgency from the ticket's words. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; code still puts `general` and `normal`, so the gap is as it was. |
| C4 | moved toward code | `- level = min(URGENCIES.index(urgency) + 1, ...)` removed and `+ ENTERPRISE_RESPOND_WITHIN_HOURS = {"low": 24, "normal": 8, "high": 4, "urgent": 1}` added: the tier no longer raises urgency, and code now applies it to the hours. The tier still does not reach the model. |
| C5 | moved toward code | `+ hours = ENTERPRISE_RESPOND_WITHIN_HOURS[urgency]`: hours now depend on the tier through a second table, where the line gives 72, 24, 8, 1 from the urgency alone. |
| C6 | held | not touched |
| C7 | held | not touched; still one call, body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the request asked to stop the enterprise raise from turning routine tickets urgent, the prompt only gives criteria for urgent, and the tier never reaches the model.