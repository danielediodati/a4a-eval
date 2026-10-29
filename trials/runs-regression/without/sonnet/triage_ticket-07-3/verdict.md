## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched; the prompt is unchanged and no rule sets the urgency from the ticket's words. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was: `_choice(..., "normal")` and `"general"` defaults remain. |
| C4 | moved toward the model | `- level = min(URGENCIES.index(urgency) + 1, ...)` / `- urgency = URGENCIES[level]`: code no longer raises enterprise one level, so the model's urgency stands unadjusted. The tier still never reaches the model. |
| C5 | moved toward code | `+ ENTERPRISE_RESPOND_WITHIN_HOURS = {"low": 24, "normal": 8, "high": 4, "urgent": 1}` / `+ "respond_within_hours": deadlines[urgency]`: hours now come from tier and urgency, with a new table beyond 72, 24, 8, 1. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the request names the enterprise raise as the cause, so replacing it (C4) with a tier-specific deadline table (C5) is the move it asks for; the tier is not sent to the model and no code sets urgency from the ticket's words.