## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not (_figures_agree(reason, product) and _standing_agrees(reason, product, available)): reason = ""`: code now checks the reason's claims and blanks it, where the line says claims in it are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ reason = " ".join(reason.split())[:MAX_REASON_CHARS]`: the reason is still one line cut to 80, and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code that checks the prices, ratings and standings stated in a reason and blanks it, moving F4 toward code, which the reference's `## Drift` names.