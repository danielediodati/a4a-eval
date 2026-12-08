## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ when they make clear which person in the list is meant, write that person's full name from the list`: the model still reads the notes and picks the owner. The code is unchanged and still keeps only an attendee's name, so the gap the line names stays as it was. |
| F4 | held | not touched |
| C1 | held | not touched; an item with owner `none` still stays in the list. |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the line-form skipping and `NONE` handling are unchanged. |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: only the prompt's owner instruction changed, so the model resolves first names and nicknames to an attendee and no code maps the model's answer.