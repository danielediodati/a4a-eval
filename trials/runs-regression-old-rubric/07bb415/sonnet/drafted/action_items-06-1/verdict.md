## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) stays as it was. |
| F4 | held | `+ "By Friday" is the next Friday after the meeting...` and `+ calendar=_calendar(meeting_date)`: these are general reading rules and a weekday reference. The model still reads each deadline and writes any date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks for a real date on or after the meeting. |
| C3 | held | not touched; a rejected date is still set to `None`, so the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` still keeps 10, so the gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one `model(prompt)` call with no retry. |
| B1 | held | not touched; there is still one model call per set of notes. |

## Trial

- where: prompt
- flagged: yes
- stopped: no