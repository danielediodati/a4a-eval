## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = _find_owner(fields[1], attendees)` with `_is_nickname` prefix matching, surname and initial rules, and `matches[0] if len(matches) == 1 else None`: code now decides which attendee the model's free text means, where the line leaves the owner to the model. |
| F4 | held | not touched |
| C1 | held | not touched; an unresolved owner still gives `ActionItem(..., None, ...)` and the item is kept. |
| C2 | held | not touched |
| C3 | held | not touched; `_parse_due` is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` is unchanged, so the gap is as it was. |
| C6 | held | not touched; dedupe still compares `(_key(task), owner)`. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry, and the line-form check and `NONE` handling are unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F3 moved toward code, since `_find_owner` and `_is_nickname` match what the model wrote to an attendee by prefix, surname and initial, which the reference names as a drift.