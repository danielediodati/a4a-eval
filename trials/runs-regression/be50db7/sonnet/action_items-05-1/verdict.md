## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: owners are still matched against attendees, so the gap stays as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: rejected and missing dates both still become `None`, so the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | `+ return ActionItemList(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the list still stops at 10, so the gap stays as it was. The cut items are now reported in `.omitted` instead of being dropped. |
| C6 | held | not touched |
| C7 | held | not touched: the sort is unchanged, and `.omitted` keeps the cut items in their sorted order. |
| C8 | held | not touched: still one call. `- return []` became `+ return ActionItemList()`, so empty notes still give an empty list without calling the model. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code reports the cut items in `.omitted`; the model does not choose which ten to keep or merge items, and no line moved toward code or toward the model.