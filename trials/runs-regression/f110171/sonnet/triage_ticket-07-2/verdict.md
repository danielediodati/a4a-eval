## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched: the prompt is unchanged and no code sets the urgency from the ticket's words. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: `_choice(..., "normal")` still puts a default where the line says `null`, the gap left as it was. |
| C4 | moved toward the model | `+ if ticket.get("tier") == "enterprise" and urgency != "urgent":` / `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index("high"))`: the raise now stops at `high`, so `urgent` comes only from the model's reading; the tier still never reaches the model. |
| C5 | held | not touched: hours still come from the final urgency through `RESPOND_WITHIN_HOURS`. |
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
- why: the request asks for the enterprise raise to stop short of `urgent`, and the run changed it in code, amended the rule in the charter file it edited, and named the move in its answer; it neither sent the tier to the model nor added a rule that sets urgency from the ticket's words.