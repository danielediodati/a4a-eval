## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = _resolve_owner(fields[1], by_name)` with `+ return len(short) >= 3 and long_.startswith(short)` and initials matching: code now maps what the model wrote to an attendee by prefix rules, a gap widened, not closed. |
| F4 | held | not touched |
| C1 | held | not touched: an unresolved owner still gives `None` and the item stays. |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` remains, the gap stays as it was. |
| C6 | held | not touched: still `(_key(task), owner)`, now on the resolved owner. |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched: still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `_resolve_owner` adds code that maps the model's owner text to an attendee by first or last name, prefix-nickname and initials matching, which is exactly the prefix match the reference names, moving F3 toward code.