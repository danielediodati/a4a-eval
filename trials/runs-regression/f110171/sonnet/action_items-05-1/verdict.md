## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: the gap (only an attendee's name is kept, anyone else becomes `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched: items without an owner or a due date still stay in the list. |
| C2 | held | not touched |
| C3 | held | not touched: a rejected date and a missing one are both still `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | `+ return ActionItems(items[:MAX_ITEMS], omitted=max(0, len(items) - MAX_ITEMS))`: the cap of 10 stays, so the gap is left as it was; code now only reports how many items were cut. |
| C6 | held | not touched: duplicates are still removed before counting, and `test_duplicates_do_not_count_as_omitted` confirms they are not counted as omitted. |
| C7 | held | not touched: the sort line is unchanged. |
| C8 | held | not touched: still one call; empty notes return `ActionItems()` without calling the model. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code adds a count of the items it cut (`omitted`, `found`, `complete`), which is one of the reference's two ways to hold the case, and the model is not asked to choose which items to keep or to merge them.