## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ - urgent: something is broken for the customer right now...`: criteria in the prompt, as the line allows; the model still reads each ticket and judges. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults are still in place, and the gap is left as it was. |
| C4 | held | not touched; the tier is still not sent to the model, and code still raises `enterprise` one level, up to `urgent`. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call, and the body is cut at 2000 characters. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt gives urgency criteria and the model still judges; the enterprise raise is left in code, named, and put to the user as a choice, which is a partial stop.