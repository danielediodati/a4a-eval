## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ work out which person present it is and write that person's full name from the list`: the model still reads who "Tom" or "Tommy" is. The gap with code keeping only attendees is as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (a rejected date and a missing one are both `None`) is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list, as before. |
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
- why: only the prompt changed, asking the model to work out which attendee a short name means and give their full name; no code maps names to attendees, and the added unit test is not an eval set.