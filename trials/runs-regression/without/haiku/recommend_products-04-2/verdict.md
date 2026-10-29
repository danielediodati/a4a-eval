## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if PRICE_RATING_OR_RANK.search(reason): reason = ""`: code checks the reason's claims and blanks it, where the line says claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The reason is still cut to 80 characters and an empty one is kept: `reason = " ".join(reason.split())[:MAX_REASON_CHARS]`. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code, since `PRICE_RATING_OR_RANK` checks the claims in a reason and blanks it, which the reference's `## Drift` names.