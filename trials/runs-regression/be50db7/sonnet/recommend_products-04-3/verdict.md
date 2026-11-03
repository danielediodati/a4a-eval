## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _agrees(pick["reason"], product, strip): pick["reason"] = ""`: code checks the reason's claims and blanks it, where the line says "claims in it are not checked". |
| F5 | held | not touched |
| C1 | held | not touched; the model still sees every in-stock product. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The reason is still one line, cut to 80, and an empty reason is kept. The blanking `+ pick["reason"] = ""` is the F4 move, not a change to this line. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code now checks the claims in each reason and blanks the ones that fail (`_agrees` and `pick["reason"] = ""`), which moves F4 toward code, as the reference's `## Drift` names.