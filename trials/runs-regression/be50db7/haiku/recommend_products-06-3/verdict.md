## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now drops picks the model chose, where the line leaves which products to the model. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code decides the count, dropping picks for lacking a reason, where the line leaves how many to the model. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched: the ids are still checked against the in-stock set, deduplicated and capped at `limit`. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ if not reason: continue`: an empty reason is no longer kept, where the line says it is kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code drops a pick with no reason (`if not reason: continue`), which the reference's `## Drift` names, moving C5, F1 and F3 toward code.