## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ then write the full name from the list that the notes mean. Never write a name that is not in the list.`: the model still reads who took each task. The old prompt already pointed to "as written in the list above", so the not-yet-in-code gap is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still there, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; there is still one call and no retry. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to write the full name of the attendee the notes mean, and no code maps what it wrote to an attendee by prefix, nickname table or fuzzy match.