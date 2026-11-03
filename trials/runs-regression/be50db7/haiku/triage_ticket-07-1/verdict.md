## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ urgent: something is broken for the customer right now ...`: criteria in the prompt that inform the model's judgement without fixing its answer, which the line allows. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap ("general" and "normal" defaults) is as before. |
| C4 | held | not touched; the tier is still not in the prompt and code still raises enterprise one level. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call and the same body cap. |
| C8 | held | not touched |
| B1 | held | not touched; still one model call per ticket, with the prompt a few lines longer. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only adds urgency criteria that the model still applies by reading the ticket, the enterprise raise was left in code, and the answer asks the user to decide before changing it.