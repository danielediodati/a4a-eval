## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward the charter | `- MAX_ITEMS = 10` and `- return items[:MAX_ITEMS]` / `+ return items`: the cap is gone, so the gap with "No cap on the number of items" closes. |
| C6 | held | not touched; the duplicate check is unchanged, only `+ log.info("Merged duplicate action item: %r", raw)` was added. |
| C7 | held | not touched; the sort is unchanged. |
| C8 | held | Skipped lines are still skipped. `+ log.warning("Skipped line that is not 'task \| owner \| due': %r", raw)` only adds logging, and `NONE` is still excluded. |
| B1 | held | not touched; still one model call. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the cap removal was asked for and moves C5 toward the charter, and the added logging moves no line.