## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | held | `+ "by Friday" means that Friday itself, the first one after the meeting day` and the `_calendar` weekday list are reading criteria. The model still maps each phrase to a date; no code parses phrases. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and an absent one are both still `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call, with no retry. |
| B1 | held | not touched; one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives a weekday calendar and says how "by Friday" and "end of next week" are read, but the model still works out each date; no code maps a phrase to a date.