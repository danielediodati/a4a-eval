## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if FIGURE_CLAIM.search(reason): reason = ""`: code now checks the claims in each reason with a word list and blanks those that mention price, rating or standing. The line says claims are not checked. |
| F5 | held | not touched. The word list is English only, but the reason's language is still left to the model. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | Reasons are still normalized to one line, cut to 80, and an empty reason is kept. The new blanking concerns content (F4), not format. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no