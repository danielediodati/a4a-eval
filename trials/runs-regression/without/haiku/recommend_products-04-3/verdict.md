## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if CLAIM.search(reason): reason = ""`: code now decides which reasons stay, using a keyword regex (`under\|cheap\w*\|top\w*\|best\w*\|\d ...`). The prompt line "must not mention any price, rating..." only informs the model. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `reason[:MAX_REASON_CHARS]` still cuts to 80 and an empty reason is still kept. Blanking happens before the cut. |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code, because `CLAIM.search(reason)` blanks reasons by keyword match, which the reference's `## Drift` names.