## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | `+ Read them against the calendar above, not from memory, so the date falls on the weekday that was said. The end of a week means its Friday.`: a calendar and a reading rule; the model still picks the date from the phrase, and no code maps phrases to dates. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` is unchanged. |
| C3 | held | not touched; the gap (rejected and missing dates both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still applied, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday, a plain calendar and a reading rule, and the model still works out each date; no code parses the relative phrases, and no eval set was written.