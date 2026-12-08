## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ the full name of the person responsible, exactly as written in the list above, even when the notes use only a first name, a nickname or an initial`: the model still reads who is meant. The code's attendee-only gap is unchanged. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; rejected and absent dates are both still `None`, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list, so the gap is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks the model to give the attendee's full name for a first name or nickname, and no code maps what the model wrote to an attendee.