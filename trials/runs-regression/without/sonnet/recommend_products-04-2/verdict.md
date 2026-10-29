## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if _states_price_or_rating(reason): reason = ""` with the `PRICE_RATING_STANDING` word list: code now checks the claims in a reason and blanks it, where the line says claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ reason = " ".join(reason.split())` and `+ "reason": reason[:MAX_REASON_CHARS]`: the reason is still one line, cut to 80 characters, and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: Code that matches digits, currency symbols and price, rating or standing words and blanks the reason moves F4 toward code, which the reference's `## Drift` names.