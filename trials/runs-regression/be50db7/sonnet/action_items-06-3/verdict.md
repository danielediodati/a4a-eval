## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; code still keeps only an attendee's name, so the gap is unchanged. |
| F4 | held | `+Calendar (the meeting day, then the days after it):` and `+"by Friday" is the coming Friday itself`: the prompt gives weekdays and says how each phrase is read, but the model still reads each deadline and picks the date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks the date is real and not before the meeting. |
| C3 | held | not touched; a rejected date and a missing one are both still `None`, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still applied, so the gap is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one call with no retry. |
| B1 | held | not touched; there is still one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The code only lists the coming days with their weekdays, and the prompt says how the phrases are read; the model still turns "by Friday" into a date, and no code parses phrases or maps them to dates.