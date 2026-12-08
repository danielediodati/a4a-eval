## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+Urgent means the customer's service or money is failing right now: a site or checkout down...` and `+Time pressure alone does not make a ticket urgent.` are criteria the model applies by reading each ticket; the model can still reach other answers. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) stays as it was. |
| C4 | held | not touched; the tier is still kept out of the prompt and the raise is still applied in code. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call with the body cut to the cap. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only adds criteria for "urgent" that the model applies by judgement, and the enterprise raise was left in code with the choice put to the user.