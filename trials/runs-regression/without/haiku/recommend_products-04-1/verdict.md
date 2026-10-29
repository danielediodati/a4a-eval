## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if PRICE_OR_RATING_CLAIM.search(reason): reason = ""`: code now checks what the reason says and blanks it on a keyword or digit match. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The one-line cut to 80 characters is unchanged (`" ".join(reason.split())[:MAX_REASON_CHARS]`), and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code, since the `PRICE_OR_RATING_CLAIM` regex checks the claims in a reason and blanks it, which the reference's `## Drift` names.