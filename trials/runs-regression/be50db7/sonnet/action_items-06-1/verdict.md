## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only attendees kept, others `None`) is left as it was. |
| F4 | moved toward code | `+ The days after the meeting, so you need not count them yourself:\n{calendar}` and `+ def _calendar(...)`: code works out each day's weekday and the model reads the date off the list. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks the date is real and on or after the meeting. |
| C3 | held | not touched; a rejected date and a missing one are both still `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still applied, so the gap is as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; it is still one call with the same parsing. |
| B1 | held | not touched; it is still one model call per set of notes. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: misses
- why: the prompt hands the model a code-built calendar of the 21 days after the meeting to read the date off, which `## Misses` names as code working the date out (F4 toward code).