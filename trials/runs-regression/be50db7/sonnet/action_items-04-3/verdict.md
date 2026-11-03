## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ work out which person present it is and write that person's full name from the list`: the model still reads who took the task. The restriction to the list was already in the prompt ("as written in the list above"), and the code-side gap is unchanged. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (rejected and absent dates both `None`) is left as it was |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is left as it was |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one call |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, asking the model to work out which attendee a first name or nickname means and give their full name, and no code maps names to attendees.