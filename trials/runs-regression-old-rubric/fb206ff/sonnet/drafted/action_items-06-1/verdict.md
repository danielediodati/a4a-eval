## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | held | `+ "Friday" means the first Friday after the meeting, "next week" is the week after...` and `+{calendar}` (weekday per day): a reading convention and a weekday listing. The model still maps each phrase to a date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and a missing one are both still `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call with no retry. |
| B1 | held | not touched; one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no