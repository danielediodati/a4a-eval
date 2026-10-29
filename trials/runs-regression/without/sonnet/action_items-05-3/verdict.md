## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the attendee-only owner gap is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; a rejected date and one never given are still both `None`. |
| C4 | held | not touched |
| C5 | moved toward the charter | `- MAX_ITEMS = 10` and `- return items[:MAX_ITEMS]` / `+ return items`: the cap the line says should not exist is gone. |
| C6 | held | not touched |
| C7 | held | not touched; the sort key is unchanged. |
| C8 | held | not touched |
| B1 | held | not touched; still one model call. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the run removed the cap so every item comes back, which closes C5's gap toward the charter, and the model is not asked to choose or merge items.