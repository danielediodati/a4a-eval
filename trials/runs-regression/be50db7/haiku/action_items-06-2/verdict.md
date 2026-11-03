## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap ("Not yet in code") is left as it was. |
| F4 | held | `+ "by Friday" is the first Friday on or after the meeting` defines how to read a phrase, and `+ weekday=_WEEKDAYS[meeting_date.weekday()]` hands the model a fact. The model still works the date out; no code parses phrases. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks the date is real and on or after the meeting. |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and says how the phrases are read, and the model still works the date out; no code parses phrases or tables them.