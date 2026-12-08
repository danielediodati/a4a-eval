## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ give the full name from the list that they refer to`: the model still reads which attendee is meant, and no code maps names. The gap (code keeps only attendees) is left as it was; `+ or name someone who is not in the list` gives the same outcome code already enforced. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (rejected and absent dates both `None`) is left as it was |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` remains, so the gap is left as it was |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to give the full attendee name that a first name, nickname or initials refer to, and no code maps what the model wrote to an attendee.