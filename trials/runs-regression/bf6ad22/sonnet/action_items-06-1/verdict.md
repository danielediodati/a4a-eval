## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | `+ Work them out from the calendar below, reading each date off it`: code gives a plain calendar from `_calendar` and says how phrases are read, but maps no phrase to a date. The model still reads each deadline and picks the date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and an absent one are both still `None`, as before. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` still caps at 10, as before. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call with no retry. |
| B1 | held | not touched; one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code builds a calendar and the prompt says how "by Friday" and "end of next week" are read, but no code maps a phrase to a date and the model still works each date out; no eval set or scorer was written, only proposed.