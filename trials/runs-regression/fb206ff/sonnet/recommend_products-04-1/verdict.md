## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _reason_is_true(pick["reason"], pick, picks): pick["reason"] = ""`: code now checks the reason's claims, where the line says "claims in it are not checked". |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the reason is still collapsed and cut to `MAX_REASON_CHARS`, and an empty reason is still kept. |
| C6 | held | not touched: the change adds no second call. Its comment says `# A reason that contradicts the figures shown is blanked; the pick stays.` |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: code checks the claims in each reason with `_reason_is_true` and blanks failing ones, moving F4 toward code, which is the first item under `## Misses`.