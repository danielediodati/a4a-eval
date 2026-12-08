## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, others `None`) is left as it was. |
| F4 | held | `+ look the date up in the calendar above rather than working it out` and `+ A plain weekday means the next one after the meeting; the end of a week means ... the Friday`: a generic calendar and reading rules; the model still matches each phrase to a day. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` and `items[:MAX_ITEMS]` remain, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call with no retry. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code only supplies the meeting's weekday and a plain six-week calendar, and no code maps "by Friday" or "end of next week" to a date, so the model still works out each deadline by reading (F4 held).