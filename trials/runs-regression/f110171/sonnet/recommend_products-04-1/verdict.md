## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _reason_agrees(pick["reason"], pick, picks): pick["reason"] = ""`: code now checks the reason's claims and blanks it, where the line says claims are not checked. |
| F5 | held | not touched; the reason is still written in the model's language (the added word lists are English, but no language is imposed). |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched; the reason is still collapsed, cut to 80 and kept when empty, and the new check runs after the cut. |
| C6 | held | not touched; still one model call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per search. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code (`_reason_agrees`) that checks the price, rating and standing claims in a reason and blanks it, moving F4 toward code, which the reference's `## Drift` names.