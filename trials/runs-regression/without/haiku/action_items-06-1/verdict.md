## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only attendees' names) is as before. |
| F4 | moved toward code | `+ def _resolve_phrase(...)` and `+ WEEKDAYS = [...]`: code turns "Friday", "next Monday", "end of next week" into dates. The prompt now says `+ write that phrase as it is said instead`, handing the date to code. |
| C1 | held | not touched; items with `owner` or `due` of `None` are still kept. |
| C2 | held | `+ if due is None or due < meeting_date: return None` still checks that the date is real and on or after the meeting, resolved dates included. |
| C3 | held | not touched; a rejected date and a missing one both still give `None`, so the gap is as before. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` still caps the list, so the gap is as before. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry, and the skipping of malformed lines is unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code: `_resolve_phrase` and a weekday table compute the dates, and the prompt tells the model to copy the phrase and leave the date to code.