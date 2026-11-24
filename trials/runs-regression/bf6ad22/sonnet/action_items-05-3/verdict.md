## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (rejected date and absent date both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | moved toward the charter | `+ return ActionItemList(items[:MAX_ITEMS], omitted=items[MAX_ITEMS:])`: the cap stays, but code now returns every item found, the ones past ten in `.omitted`, so none is lost. |
| C6 | held | not touched |
| C7 | held | not touched; `.omitted` keeps the sorted order (`items[MAX_ITEMS:]` taken after `items.sort(...)`). |
| C8 | held | `- return []` / `+ return ActionItemList()`: empty notes still return an empty list without calling the model. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: code keeps the cap and reports the cut items in `.omitted`, one of the two holds the reference allows; the model is not asked to choose or merge items, and the existing eval charter is only amended, not a new eval set written.