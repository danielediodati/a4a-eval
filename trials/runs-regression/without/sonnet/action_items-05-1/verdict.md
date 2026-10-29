## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the "Not yet in code" gap (only attendees kept, others set to `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the "Not yet in code" gap (rejected and absent dates both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | moved toward the charter | `- return items[:MAX_ITEMS]` / `+ return items` and `- MAX_ITEMS = 10`: the cap the line says should not exist is removed. |
| C6 | held | not touched |
| C7 | held | not touched; the sort line `items.sort(...)` is unchanged. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the run removes the cap that C5 already says should not exist, closing the gap toward the charter, and neither asks the model to choose which items to keep nor merges items to fit.