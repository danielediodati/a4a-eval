## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only attendees kept, others set to `None`) is left as it was. |
| F4 | held | `+ a bare weekday means the next one after the meeting, and "next week" means the calendar week after...`: a reading rule. The `_calendar` table lists every day, not phrases mapped to dates, so the model still works each date out. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected due date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is kept, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one `model(prompt)` call and no retry. |
| B1 | held | not touched; still one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday, a weekday-labelled calendar and reading rules, but the model still turns "by Friday" and "end of next week" into dates, and no code maps phrases to dates.