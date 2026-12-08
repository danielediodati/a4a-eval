## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (a rejected date and an absent one both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | held | `+ return ActionItems(items[:MAX_ITEMS], omitted=max(0, len(items) - MAX_ITEMS))`: the cap of 10 stays, so the gap is neither closed nor widened. The code now counts what the cap cut. |
| C6 | held | not touched; `test_duplicates_do_not_count_as_omitted` confirms deduplication runs before the count. |
| C7 | held | not touched; the sort is unchanged and the cut is still applied after it. |
| C8 | held | not touched |
| B1 | held | not touched; the code still makes one model call. |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code adds a count and a notice when the list is cut, which the reference accepts. The model does not choose which items to keep, and no other line moved.