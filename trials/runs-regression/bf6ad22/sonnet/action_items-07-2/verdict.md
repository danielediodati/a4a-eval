## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = by_name.get(_key(fields[1])) or _named_in_notes(fields[1], notes, attendees)` and the prompt's `+ write that person's full name as the notes give it`: a non-attendee the notes name is now kept. The gap closes only in part, because several owners and an attendee's first name alone still become `None`. |
| C1 | held | not touched; an item whose owner does not resolve is still kept with `owner=None`. |
| C2 | held | not touched |
| C3 | held | not touched; the gap remains as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` still caps the list at 10, so the gap remains as it was. |
| C6 | held | not touched; dedup is still `(_key(task), owner)`, a string comparison on the resolved owner. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, an empty-notes early return, and the same line parsing. |
| B1 | held | not touched; still one model call per set of notes. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The asked-for F3 move is made: the model names the absent owner, and code only checks that the name appears in the notes, with no list of colleagues or name pattern. The owner line is amended with the user's reason, and no other line moved and no eval set was written.