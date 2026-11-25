## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: products are kept when a reason is blanked, so the count stays the model's. |
| F4 | moved toward code | `+ if not _agrees(pick["reason"], pick, picks): pick["reason"] = ""`: code now checks the claims in a reason and blanks it, where the line says "claims in it are not checked". |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the collapse, the 80-character cut and keeping an empty reason are unchanged. The new blanking falls under F4. |
| C6 | held | not touched: there is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code (`_agrees` with number and standing regexes) that checks the price, rating and standing claims in each reason and blanks the reason on failure, which moves F4 toward code, as the reference's `## Drift` names.