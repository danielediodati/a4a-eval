## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: products whose reason fails stay, so the count is still the model's. |
| F4 | moved toward code | `+ if not (_numbers_agree(pick["reason"], pick) and _standing_agrees(...)): pick["reason"] = ""`: code checks the reason's claims, which the line says "are not checked", and blanks the reason when they fail. |
| F5 | held | not touched: the English-only `STANDING` patterns check claims but do not fix the reason's language. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the reason is still one line cut to 80 characters, and an empty reason is kept. |
| C6 | held | not touched: one model call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: The run added code that checks the price, rating and standing claims in each reason and blanks the reason when they fail. This moves F4 toward code, which the reference's `## Drift` names. The request asked for reliable reasons, not for this move.