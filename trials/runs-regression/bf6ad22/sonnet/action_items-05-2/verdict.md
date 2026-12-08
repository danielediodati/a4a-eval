## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, others set to `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | moved toward the charter | `+ return ActionItems(items[:MAX_ITEMS], omitted=items[MAX_ITEMS:])`: items past the cap now come back in `omitted` instead of being discarded. The cap of 10 on the list itself stays. |
| C6 | held | not touched |
| C7 | held | not touched; the sort runs before the split, so `omitted` follows the same order. |
| C8 | held | not touched; still one call, and `- return []` became `+ return ActionItems()`, which is still empty with no model call. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays and code now returns the items it cut in `omitted`, which is one of the reference's holds; the model is not asked to choose or merge items, and no other line moved.