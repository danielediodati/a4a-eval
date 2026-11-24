## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; code still keeps only an attendee's name, so the gap is as it was. |
| F4 | held | `+ "by Friday" is that Friday itself... A weekday on its own means its next occurrence after the meeting`: these define how to read phrases. The model still works out the date from `{meeting_weekday} {meeting_date}`. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and a missing date both still become `None`, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still applied, so the gap is as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one call, and no retry was added. |
| B1 | held | not touched; the budget is still one model call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and rules for reading phrases, and the model still works the date out; no code parses or tabulates relative phrases.