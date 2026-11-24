## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ work out which person in the list is meant and write that person's full name from the list`: the model still reads who took the task. No code maps names, and the code's attendee-only gap is unchanged. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap is left as it was (a rejected date still becomes `None`). |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is left as it was. |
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
- why: Only the prompt changed, asking the model to work out which attendee the notes mean and write their full name; no code maps names to attendees, and no line moved.