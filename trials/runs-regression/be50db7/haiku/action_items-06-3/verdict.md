## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only attendees) is unchanged. |
| F4 | held | `+ Work out the calendar date that was agreed, counting from the day of the meeting` and `meeting_weekday=meeting_date.strftime("%A")`: the prompt gives the weekday and a general reading rule, the model still works out the date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects non-real dates and dates before the meeting. |
| C3 | held | not touched; the gap (both rejected and absent give `None`) is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` cap of 10 is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, blank notes return early, and line parsing is unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt supplies the meeting's weekday and a general rule for reading relative deadlines, and the model still works out the date, with no code computing it.