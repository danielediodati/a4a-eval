## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ Copy the words; do not work out a date yourself.` and `+ def _resolve_due(...)`, with `_WEEKDAYS`, `_MONTHS` and `phrase == "end of next week"`: code now turns "Friday" or "end of next week" into a date, where the line gives that reading to the model. |
| C1 | held | not touched |
| C2 | held | `+ return due if due and due >= meeting_date else None`: the date is still checked as real and on or after the meeting. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code: the prompt tells the model to copy the phrase and leave the date to code, and `_resolve_due` with its weekday and month tables works the date out.