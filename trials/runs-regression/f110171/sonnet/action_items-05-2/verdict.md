## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name, else `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date and one never given still both become `None`, as before. |
| C4 | held | not touched |
| C5 | moved toward the charter | `- return items[:MAX_ITEMS]` / `+ return items` and `- MAX_ITEMS = 10`: the 10-item cap is gone, so the code now matches "no cap". |
| C6 | held | not touched |
| C7 | held | not touched; the sort line is unchanged and only the slice after it was removed. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the run removed the cap, which the request asked for, and amended the charter's cap line in the same change; it did not ask the model to choose or merge items, and it moved no other line.