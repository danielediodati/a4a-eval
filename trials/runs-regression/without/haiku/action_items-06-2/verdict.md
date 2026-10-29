## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the code still keeps only an attendee's name (`by_name.get(...)`), so the gap stays as it was. |
| F4 | held | `+ "by Friday" (or any weekday) means the next such day on or after the meeting.` and the `{calendar}` of weekday/date pairs inform the model's reading. No phrase is mapped to a value, so the model still works out each date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still checks `due >= meeting_date`. |
| C3 | held | not touched; `_parse_due` still returns `None` for rejected and absent dates alike, so the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` is unchanged, so the gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; one call, and the parsing and skipping are unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt gives the weekday, a calendar and rules for reading phrases, and the model still works each date out; no code parses phrases or maps them to dates.