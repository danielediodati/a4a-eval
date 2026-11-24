## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ when the notes make clear which person in the list that is, write their full name from the list`: the model still reads the notes and picks the attendee. No code maps names, and the attendee-only check is as before, so the gap stays as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, asking the model to give the attendee's full name when the notes make clear who is meant; no code maps names to attendees, and no line moved.