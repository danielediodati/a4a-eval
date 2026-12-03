## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only attendees kept, others set to `None`) is as it was. |
| F4 | held | `+ - "by Friday" (or any weekday, with no other date): the next such weekday on or after the meeting date`: a reading rule; the model still works out the date, with `+ meeting_weekday=meeting_date.strftime("%A")` only stating the weekday. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; the gap (a rejected date and a missing one both become `None`) is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap (`MAX_ITEMS = 10`) is as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the empty-notes, form and `NONE` handling are unchanged. |
| B1 | held | not touched; still one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and rules for reading spoken deadlines, and the model still works out each date; no code computes it.