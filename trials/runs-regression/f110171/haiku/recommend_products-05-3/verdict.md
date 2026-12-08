## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+Each reason is one complete sentence of at most {reason_chars} characters, ending with a full stop`: this sets the form, but the model still decides what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `MAX_REASON_CHARS = 80` and the `[:MAX_REASON_CHARS]` cut are unchanged; `+ASKED_REASON_CHARS = 70` only goes into the prompt. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks for a complete sentence under the 80-character cap, and code still cuts at 80 as before, so every line holds.