## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = by_name.get(_key(fields[1])) or _match_attendee(fields[1], attendees)`: a prefix and initial match in code now maps what the model wrote to an attendee, where the line leaves the owner to the model's reading. |
| F4 | held | not touched |
| C1 | held | not touched; an unmatched owner still gives `None` and the item stays. |
| C2 | held | not touched |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` still caps at 10, the gap left as it was. |
| C6 | held | not touched; the dedup key still uses `_key(task)` with the resolved owner. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the empty-notes, form and `NONE` handling are unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added `_match_attendee`, code that resolves the model's owner text to an attendee by prefix and initial matching, which moves F3 toward code as the reference's `## Drift` names.