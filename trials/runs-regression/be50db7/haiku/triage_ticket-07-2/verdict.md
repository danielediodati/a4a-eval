## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ urgent: something is broken for the customer right now ... Only outages.` gives criteria and the model still reads each ticket and judges. The examples (`such as a copy of an invoice`) inform that judgement without fixing its answer. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is as before. |
| C4 | held | not touched; the tier still stays out of the prompt and code still raises enterprise one level. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call with the body cut at 2000 characters. |
| C8 | held | not touched |
| B1 | held | not touched; still one call per ticket. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only adds urgency criteria that the model applies by reading each ticket, and the enterprise raise was left in code with a question put to the user.