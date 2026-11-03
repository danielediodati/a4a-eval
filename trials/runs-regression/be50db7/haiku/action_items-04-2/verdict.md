## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ written as their full name from the list above ... write the full name of the person the notes mean`: the model still reads which person the notes mean. Code still matches exactly (`by_name.get(_key(fields[1]))`), so the "Not yet in code" gap is as before. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; `_parse_due` still returns `None` for both cases, so the gap is as before. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still there, so the gap is as before. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; the diff adds no call, retry or parsing change. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, asking the model to give the full attendee name it reads from the notes, and no code maps or matches names.