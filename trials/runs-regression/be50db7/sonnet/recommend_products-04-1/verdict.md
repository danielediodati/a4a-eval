## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; a blanked reason keeps its pick, so the count is still the model's. |
| F4 | moved toward code | `+ if FIGURE_CLAIM.search(reason): reason = ""`: a keyword and digit match now checks the reason's claims and overrides the model's text, where the line says claims are not checked. |
| F5 | held | not touched; the English word list blanks claims but does not set the reason's language. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ reason = ""` keeps the pick with an empty reason; the one-line cut to 80 characters is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code (`FIGURE_CLAIM` with `reason = ""`) that checks the claims in a reason and blanks it, which moves F4 toward code and is the first thing the reference's `## Drift` names.