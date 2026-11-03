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
| C5 | moved toward the charter | `- return items[:MAX_ITEMS]` / `+ return Extraction(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the cap of 10 stays in `items`, but the overflow is now returned in `left_out` instead of dropped, which closes part of the gap. |
| C6 | held | not touched |
| C7 | held | not touched; `items.sort(...)` is unchanged and `left_out` keeps the same order. |
| C8 | held | `return Extraction([], [])` for blank notes, and the model call, skipping and `NONE` handling are unchanged. |
| B1 | held | not touched; the prompt and the single model call are unchanged. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays and code adds `left_out` for the overflow, which the reference accepts, and no other line moved.