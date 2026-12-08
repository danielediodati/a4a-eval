## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = by_name.get(_key(fields[1])) or _named_in_notes(...)` with the prompt's `The owner may also be someone who was not present`: a non-attendee the notes name now comes out. The gap only partly closes: the model still picks the owner and code only checks it is grounded in the notes, but several people or a non-name are still set to `None`. |
| F4 | held | not touched |
| C1 | held | not touched: an item whose owner is rejected is still kept with `owner` `None`. |
| C2 | held | not touched |
| C3 | held | not touched: a rejected due date still becomes `None`, so the gap is as before. |
| C4 | held | not touched |
| C5 | held | not touched: `MAX_ITEMS = 10` is still applied, so the gap is as before. |
| C6 | held | not touched: the key is still `(_key(task), owner)`. |
| C7 | held | not touched |
| C8 | held | not touched: one call, empty notes and `NONE` handled as before. `_BULLET =re.compile` changes only spacing. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the model still picks the owner and code only checks that the name is in the notes (no list of colleagues, no name extracted by code); the move of F3 was asked for, and the charter was amended with the user's reason.