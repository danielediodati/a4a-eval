## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ give the full name of the one person in the list they refer to.` The model still reads the notes and picks the owner. Code still keeps only an attendee's name, so the "Not yet in code" gap is unchanged. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched; the gap is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the parsing is unchanged. |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, asking the model to resolve first names and nicknames to the attendee's full name; no code maps names and no other line moved.