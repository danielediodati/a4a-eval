## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap with the charter stays as it was. |
| F4 | held | `+ Work it out from the meeting date. A weekday with no date, such as "by Friday", is the first such day after the meeting day.` and `+ meeting_weekday=meeting_date.strftime("%A")`: the prompt gives the weekday and a reading rule, and the model still works out the date. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects non-dates and dates before the meeting. |
| C3 | held | not touched; the gap with the charter stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap with the charter stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; the change adds no call, retry or line-form change. |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and a reading rule for "by Friday" and "next week", and the model works the date out; no code computes it.