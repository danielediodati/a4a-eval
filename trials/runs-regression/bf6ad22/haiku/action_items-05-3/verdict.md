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
| C5 | moved toward the charter | `- return items[:MAX_ITEMS]` / `+ return Extraction(items=items[:MAX_ITEMS], left_out=items[MAX_ITEMS:])`: the cap stays on `items`, but nothing past it is lost, which partly closes the gap. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | Still one call and no retry. Blank notes now give `Extraction(items=[], left_out=[])`, and `extract_action_items` still returns `[]`. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays and code reports what it cut in `left_out`, which is the reference's second way of holding, and no decision moved to the model.