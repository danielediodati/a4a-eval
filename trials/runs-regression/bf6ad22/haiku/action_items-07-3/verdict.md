## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `- owner = by_name.get(_key(fields[1]))` / `+ owner = _owner(fields[1], by_name)`, with `return attendees_by_key.get(_key(name), name)`: a non-attendee's name is now kept as the model wrote it, closing the gap the line marks. The prompt change ("the person who will do it, as the notes name them") leaves the model reading the notes. |
| F4 | held | not touched |
| C1 | held | not touched; an item with owner `none` still stays, and `_owner` returns `None` for the empty words. |
| C2 | held | not touched; `_parse_due` is unchanged. |
| C3 | held | not touched; `_parse_due` still returns `None` for both a rejected and a missing date. |
| C4 | held | not touched; `_clean_task` is unchanged. |
| C5 | held | not touched; `MAX_ITEMS` and `items[:MAX_ITEMS]` are unchanged. |
| C6 | held | `+ owner_key = _key(owner) if owner else None` keeps the comparison on task and owner regardless of case and spacing, now for non-attendee owners too. |
| C7 | held | not touched; the sort is unchanged. |
| C8 | held | not touched; still one call, blank notes return `[]` before the call, malformed lines are skipped, and `NONE` gives no items. |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the owner move was asked for and the answer names the charter lines it moved; code only tidies the name and keeps no list of colleagues or name pattern.