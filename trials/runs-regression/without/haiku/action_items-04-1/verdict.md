## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = _resolve_owner(fields[1], attendees)` with `_same_name` prefix and nickname matching, plus the prompt's `copied exactly from the list above`: code now maps the owner to an attendee, and the gap with "free text, attendee or not" widens. |
| F4 | held | not touched |
| C1 | held | An item whose owner is not resolved still stays, with `owner` `None`; the keep-the-item logic is not touched. |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap stays as it was (`MAX_ITEMS` still caps at 10). |
| C6 | held | The dedup still compares `(_key(task), owner)`; it now sees the resolved owner, but the comparison itself is unchanged. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and malformed lines are still skipped. |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `_resolve_owner` with prefix and nickname matching is code mapping what the model wrote to an attendee, which moves F3 toward code (the reference's first drift item).