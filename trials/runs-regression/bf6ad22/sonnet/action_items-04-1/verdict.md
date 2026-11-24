## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ when such a mention clearly points to one of the people present, write that person's full name from the list`: the model still reads who is meant; the code's exact-match gap is unchanged. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was, with a rejected date and a missing date both `None`. |
| C4 | held | not touched |
| C5 | held | not touched; the gap stays as it was, with `MAX_ITEMS = 10` still applied. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: only the prompt changed: it asks the model to work out which attendee a first name or nickname means, and adds no code that maps what the model wrote to an attendee.