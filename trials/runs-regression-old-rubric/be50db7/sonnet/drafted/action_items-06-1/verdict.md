## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; code still keeps only an attendee's name and sets anyone else to `None`, the gap left as it was. |
| F4 | held | `+ "by Friday" is that Friday itself, the first one after the meeting` and `+{calendar}` from `_calendar(meeting_date)`: a reading rule and a full list of days. Neither maps a phrase to a date, so the model still picks the deadline. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and a missing date are still both `None`, the gap left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `return items[:MAX_ITEMS]` still caps at 10, the gap left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call, with no retry. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no