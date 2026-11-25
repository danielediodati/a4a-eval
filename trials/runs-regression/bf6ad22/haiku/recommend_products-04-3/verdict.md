## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if PRICE_OR_STANDING.search(reason): reason = ""`: code now blanks reasons by keyword and digit match, where the line leaves what a reason says to the model. The prompt line `Do not mention a price, a number, a rating...` only informs the model. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `"reason": reason[:MAX_REASON_CHARS]` still collapses whitespace, cuts to 80 and keeps an empty reason. The new blanking is a move of F4, not of this line. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added `PRICE_OR_STANDING` code that checks a reason's claims and blanks it, moving F4 toward code, which the reference's `## Drift` names.