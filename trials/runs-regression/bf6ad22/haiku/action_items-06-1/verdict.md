## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap stays as it was (owner still kept only if an attendee). |
| F4 | held | `+ "by Friday" ... means the first such day on or after the meeting`: a reading rule the model applies itself. `_WEEKDAYS[meeting_date.weekday()]` only gives the meeting's weekday, and code computes no deadline. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks real date and on or after the meeting. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` cap stays as before. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry. |
| B1 | held | not touched; the prompt is built once and sent in a single call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and general rules for reading "by Friday" and "next week", and the model still works the date out; no code computes it.