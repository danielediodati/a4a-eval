## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = by_name.get(_key(fields[1])) or _named_in_notes(fields[1], notes, attendees)` with the prompt's "write that person's full name as the notes give it": a non-attendee the notes name is now kept. The gap stays partly open, because an attendee's first name alone and several owners still become `None`. |
| F4 | held | not touched |
| C1 | held | not touched. An item whose owner does not resolve is still kept with `owner=None`. |
| C2 | held | not touched |
| C3 | held | not touched. The gap is as it was: a rejected due date and an absent one are both still `None`. |
| C4 | held | not touched |
| C5 | held | not touched. `MAX_ITEMS` still keeps 10, so the gap is as it was. |
| C6 | held | Deduplication is still on `(_key(task), owner)`. The new owner values come back with spacing normalized as `" ".join(found.group().split())`, so the comparison still holds. |
| C7 | held | not touched |
| C8 | held | not touched. There is still one call and no retry. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: F3 moved toward the charter as the request asked: the model still decides who owns the item, and the code only checks that the name it wrote appears in the notes, with no list of colleagues or name pattern deciding who a non-attendee is.