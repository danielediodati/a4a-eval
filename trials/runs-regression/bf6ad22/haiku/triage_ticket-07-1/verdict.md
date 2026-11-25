## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Urgency means: - urgent: the product is broken for the customer right now...`: criteria in the prompt that inform the model's judgement, which the charter allows. The model still reads each ticket and chooses the level. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is as it was. |
| C4 | held | not touched; the prompt still carries no tier and the enterprise raise stays in code. |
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
- why: the change only adds urgency criteria to the prompt, which leaves F2 with the model; the enterprise raise stays in code and the answer asks for a decision on it.