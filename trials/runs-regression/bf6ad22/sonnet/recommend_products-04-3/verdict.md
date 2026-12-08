## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not (_numbers_agree(...) and _standing_agrees(...)): pick["reason"] = ""`: code now checks the claims the line says are not checked, and blanks the reason. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ pick["reason"] = pick["reason"][:MAX_REASON_CHARS]`: still one line, still cut to 80, and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: Code checks the price, rating and standing claims in each reason and blanks the reason when one fails, which moves F4 toward code; the reference's `## Drift` names this.