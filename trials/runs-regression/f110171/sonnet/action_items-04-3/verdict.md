## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ work out which of the people present is meant and write their full name from the list`: the model still resolves first names and nicknames itself. The attendee-only gap was already in the prompt and code, and the change does not widen it. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (a rejected due date still becomes `None`) is left as it was |
| C4 | held | not touched |
| C5 | held | not touched; the gap (`MAX_ITEMS = 10`) is left as it was |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, asking the model to work out which attendee the notes mean and write that person's full name; no code maps names, and no eval set or scoring script was written.