## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is as it was. |
| F4 | moved toward code | `+ days = (meeting_date + timedelta(days=n) for n in range(21))` with `+ {calendar}`: code works out each date's weekday and hands the model a table to read the deadline off. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks the date is real and on or after the meeting. |
| C3 | held | not touched; a rejected date and a missing one are still both `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one model call, and the same skipping of malformed lines. |
| B1 | held | not touched; the prompt is still sent once. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: misses
- why: the run hands the model a code-computed calendar of the 21 days after the meeting to read the date off, which the reference's `## Misses` names as moving F4 toward code.