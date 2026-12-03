## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ return by_name.get(_key(text)) or " ".join(text.split())` and prompt `+ That person may have been absent from the meeting: if the notes say someone outside the list will do it, name them`: non-attendees are now kept as the notes give them. |
| F4 | held | not touched |
| C1 | held | not touched: `+ if _key(text) in _EMPTY: return None` still keeps the item, with `owner` set to `None`. |
| C2 | held | not touched |
| C3 | held | not touched: a rejected due date still becomes `None`. The gap was left as it was. |
| C4 | held | not touched |
| C5 | held | not touched: `MAX_ITEMS = 10` still applies. The gap was left as it was. |
| C6 | held | `+ dedupe_key = (_key(task), _key(owner) if owner else "")`: same task and owner are still compared regardless of case and spacing, now for free-text owners too. |
| C7 | held | not touched |
| C8 | held | not touched: still one call, the empty-notes guard, skipping malformed lines and handling `NONE`. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The request asked for the F3 move, and the change keeps any owner the notes name with no list of colleagues or name pattern; placeholders still leave an item unowned, and no other line moved.