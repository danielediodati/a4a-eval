## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+"urgent" is for an emergency: something is broken for the customer right now`: criteria in the prompt, as the line allows. The model still reads each ticket and picks the level. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. The `general`/`normal` defaults remain, so the gap is as it was. |
| C4 | held | not touched. `+however important the customer.` does not send the tier to the model, and the code raise is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched. There is still one call, with the body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial