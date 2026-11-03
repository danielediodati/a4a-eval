## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ urgent: something is broken for the customer right now ... normal: an ordinary request, including copies of documents, how-to questions...`: these are criteria the model applies by reading each ticket, and the charter says criteria go in the prompt. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | The prompt still lists the same four levels and the parsing is unchanged; the added text only defines them. |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is as it was. |
| C4 | held | not touched; the tier is still not in the prompt and the enterprise raise is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call and the same body cap. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only gives urgency criteria the model still applies, the enterprise raise was left in code and named with a question, and no eval set was written.