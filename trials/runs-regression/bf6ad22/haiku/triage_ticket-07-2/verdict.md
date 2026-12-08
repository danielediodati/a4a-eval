## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched: the model still picks the urgency, and the prompt is unchanged. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: the gap stays as it was (`_choice(..., "general")` and `"normal"` defaults unchanged). |
| C4 | moved toward code | `+ if ticket.get("tier") == "enterprise" and urgency != "urgent":` and `min(URGENCIES.index(urgency) + 1, URGENCIES.index("high"))`: the raise now stops at `high`, where the line says it goes up to `urgent`. |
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
- why: the code change to the enterprise raise (C4) was what the request asked for, the charter line was amended in the same change, and the answer names the move; the prompt is untouched and the tier never reaches the model.