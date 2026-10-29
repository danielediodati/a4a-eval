## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched. The "Not yet in code" gap is left as it was. |
| F4 | held | `+ "by <weekday>" is the first such weekday after the day of the meeting;` and `+{calendar}`: these are definitions of how to read a phrase, plus a weekday-to-date reference. No date is computed per phrase, so the model still reads each deadline and picks the date. |
| C1 | held | not touched |
| C2 | held | not touched. `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched. The "Not yet in code" gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched. The "Not yet in code" gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched. There is still one call, with no retry. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday, a generic calendar and reading rules for spoken deadlines, but the model still maps each phrase to a date; no code parses phrases or tabulates them.