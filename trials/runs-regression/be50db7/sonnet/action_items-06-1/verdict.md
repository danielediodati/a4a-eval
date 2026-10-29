## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | `+ "by Friday" is that Friday itself, the first one after the meeting`, `+{calendar}`: a reading rule and a plain day-to-weekday calendar. The model still picks the date from the phrase; no code maps a phrase to a date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call. |
| B1 | held | not touched; one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The prompt gives the meeting's weekday, a calendar of the following days and a rule for reading "by Friday" and "end of next week". The model still works out each date, and no code parses relative phrases.