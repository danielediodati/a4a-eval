## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not all(word[0].isupper() for word in written): return None`, plus the attendee-subset rejection and the verbatim-in-notes search: a name pattern in code decides who counts as a non-attendee owner. Roles, lowercase names and several owners as the notes give them are still set to `None`. |
| F4 | held | not touched |
| C1 | held | `+ owner = _resolve_owner(fields[1], by_name, notes)` returns `None` and the item is still appended; the item is not dropped. |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date still becomes `None`, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` remains, so the gap is as it was. |
| C6 | held | not touched; dedup still keys on `(_key(task), owner)` after owner resolution. |
| C7 | held | not touched |
| C8 | held | not touched; still one model call. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: `_resolve_owner` adds a name pattern (capitalised words found verbatim in the notes, not a part of an attendee's name) that decides who a non-attendee owner is, which moves F3 toward code as the reference's `## Drift` names.