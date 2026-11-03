## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ Someone who was not at the meeting can own an item too, if the notes say so` and `+ owner = _resolve_owner(fields[1], by_name, notes_key)`: non-attendees named in the notes now come out as owners. The gap is only partly closed, because a first name alone or several people are still rejected by `" " not in key`. |
| F4 | held | not touched |
| C1 | held | not touched: an owner that fails the check still gives `return None`, and the item stays. |
| C2 | held | not touched |
| C3 | held | not touched: a rejected due date still becomes `None`, as before. |
| C4 | held | not touched |
| C5 | held | not touched: `items[:MAX_ITEMS]` is unchanged. |
| C6 | held | not touched: dedupe still runs on `(_key(task), owner)`. |
| C7 | held | not touched |
| C8 | held | not touched: there is still one call, and malformed lines are still skipped. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the request asked for the owner move on F3. The new check only tests the model's answer against the notes and does not decide who the owner is, and no other line moved.