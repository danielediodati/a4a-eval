## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | The cap stays (`kept = items[:MAX_ITEMS]`), so the gap is left as it was. `+ return ActionItems(kept, omitted=len(items) - len(kept))` only reports, in code, how many items the cap cut. |
| C6 | held | not touched; the dedup by `(_key(task), owner)` is unchanged, and `omitted` counts the distinct items left after it. |
| C7 | held | not touched; the sort is unchanged and runs before the cut. |
| C8 | held | Still one model call. Empty notes now `+ return ActionItems()`, an empty list, with no call. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code adds an `omitted` count, one of the two holds the reference names; no line moved, and the model is not asked to choose which items to keep or to merge them.