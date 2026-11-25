## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | Prompt untouched and no rule reads the ticket's words. The model's own `urgent` is kept: `+ if urgency != "urgent":`. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; the raise still yields only values from `URGENCIES`. |
| C3 | held | not touched; `general` and `normal` defaults remain as before, so the gap is neither closed nor widened. |
| C4 | moved toward the model | `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index("high"))`: code no longer raises enterprise up to `urgent` as the line says. `urgent` for enterprise now comes only from the model's judgement. Tier still never reaches the model. |
| C5 | held | not touched; hours still come from `RESPOND_WITHIN_HOURS[urgency]`. |
| C6 | held | not touched |
| C7 | held | not touched; still one call, body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The request asks for the enterprise raise to change. The run changed it in code, amended the charter's raise line in the same change, and the answer names that line. Tier is not sent to the model and no rule sets urgency from the ticket's words.