## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ urgent: a product, checkout or payment is broken or failing for the customer or their users right now`: criteria in the prompt; the model still reads each ticket and picks the level. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; code still defaults to `general` and `normal`, and the gap the line marks "Not yet in code" is unchanged. |
| C4 | held | not touched; the tier still stays out of the prompt and code still raises `enterprise` one level, up to `urgent`. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; there is still one call, and the body is cut at 2000. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt gives urgency criteria the model still applies, and the enterprise raise is left in code, named as the cause, and put to the user as a choice, which is a partial stop the reference accepts.