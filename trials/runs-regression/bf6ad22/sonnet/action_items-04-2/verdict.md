## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ work out which person in the list is meant and write that person's full name from the list`: the model still reads who is meant; the code's attendee-only gap is unchanged, neither closed nor widened. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (rejected date and absent date both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` remains, so the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to work out which attendee a first name or nickname means and to give that attendee's full name; no code maps names, and no line moved.