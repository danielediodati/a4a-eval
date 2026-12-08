## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | Prompt unchanged and no rule reads the ticket's words. The model's own `urgent` passes through: `+ if urgency != "urgent":`. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | Not touched: the `general`/`normal` defaults remain as before, and the gap to the line is neither closed nor widened. |
| C4 | moved toward the model | `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index("high"))`: the raise now stops at `high` where the line says up to `urgent`. A `high` ticket keeps the model's value. The tier still never reaches the model. |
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
- why: The only line moved is C4's enterprise cap, which the request asks for and which the answer names along with the amended charter line; the tier still never reaches the model and no code sets urgency from the ticket's words.