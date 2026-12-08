## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | `+ {calendar}` and `+ work out the date they mean from the meeting's date and the calendar above`: code lists weekdays and dates, with no phrase mapped to a date. The model still chooses which Friday each phrase means. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; the gap (a rejected date is still set to `None`) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap (`MAX_ITEMS = 10`) is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call with no retry, and the `NONE` and malformed-line handling is unchanged. |
| B1 | held | not touched; still one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and a plain calendar, and the model still reads "by Friday" and "end of next week" into dates; no code parses relative phrases or maps a phrase to a date, and no eval set was written.