## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _reason_agrees(pick["reason"], pick, picks): pick["reason"] = ""` with regex checks on price, rating and standing: code now checks the claims in the reason, where the line says they are not checked. |
| F5 | held | not touched |
| C1 | held | not touched: every in-stock product is still listed in the prompt. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The reason is still cut to 80 characters, and an empty one is kept. The added blanking does not loosen this line. |
| C6 | held | not touched: still one model call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added code that checks the price, rating and standing claims in each reason and blanks the reason on a mismatch, moving F4 toward code as the reference's `## Drift` names.