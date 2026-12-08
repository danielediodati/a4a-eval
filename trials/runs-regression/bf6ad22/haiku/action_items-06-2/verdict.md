## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the owner is still looked up in `by_name`, so the gap is as it was. |
| F4 | held | `+ Calendar around the meeting ... Use it to work out what a deadline such as "by Friday" ... means`: the prompt lists the weekdays and dates, and the model still maps each phrase to a date. No phrase table or parser is added. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects dates that are not real or fall before the meeting. |
| C3 | held | not touched; the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one call to `model(prompt)`, with no retry. |
| B1 | held | not touched; there is still one model call per set of notes. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt gives the weekday and a two-week calendar and the model still works out each date, so no code maps a phrase to a date and F4 holds.