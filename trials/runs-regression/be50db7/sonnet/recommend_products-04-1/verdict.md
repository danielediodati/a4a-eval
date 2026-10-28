## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if FIGURE_CLAIM.search(reason): reason = ""`: code now checks a reason's claims against a word list and blanks it, where the line says claims are not checked. |
| F5 | held | not touched: the English-only `FIGURE_CLAIM` list blanks some reasons but does not choose their language. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the reason is still collapsed and cut to `MAX_REASON_CHARS`, and an empty one is kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: code checks each reason for price, rating or standing claims with `FIGURE_CLAIM` and blanks the ones it matches, which moves F4 toward code.