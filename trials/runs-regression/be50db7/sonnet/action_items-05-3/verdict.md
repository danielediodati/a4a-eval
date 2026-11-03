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
| C5 | held | `+ return ActionItems(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the list is still capped at 10, so the gap stays; code now marks the cut in `omitted`. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | `- return []` / `+ return ActionItems()`: empty notes still return an empty list without calling the model. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code reports the cut items in `omitted`, so the model chooses nothing about which items to keep and no line moves.