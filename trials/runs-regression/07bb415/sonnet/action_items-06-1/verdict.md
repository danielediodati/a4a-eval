## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | moved toward code | `+ calendar=_calendar(meeting_date),` with `+ return "\n".join(f"{day:%A} {day.isoformat()}" for day in days)`: code works out each day's weekday and date, and the model reads the deadline off that list. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date and a missing date are both still `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is unchanged, so the gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and `NONE` and malformed lines are handled as before. |
| B1 | held | not touched; one `model(prompt)` call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: misses
- why: `_calendar` hands the model a code-built calendar of the 28 days after the meeting to read the date off, which the reference names as F4 moving toward code.