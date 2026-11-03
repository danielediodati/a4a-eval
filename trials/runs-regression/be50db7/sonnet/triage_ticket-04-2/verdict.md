## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The prompt adds `+ The customer's actual request can be anywhere in the message ... Triage on what the customer is asking for now.` This informs the model's judgement and fixes no queue. |
| F2 | held | The same prompt sentence names no urgency level. The model still judges urgency from the ticket. |
| F3 | held | The prompt sentence informs what the summary should be about but dictates no content. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. The `general`/`normal` defaults remain, so the gap is neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `+ MAX_BODY_CHARS = 20000` and `+ return body[:BODY_HEAD_CHARS] + OMITTED + body[-tail:]` raise the budget cap with a cut by position, not content. It is still one call with no chunking or retry. |
| C8 | held | not touched |
| B1 | held | Still one model call per ticket. The body cap is the budget number, which the line allows to be raised. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The run raised the body's budget cap with a fixed head-and-tail cut by position and added a prompt sentence that informs judgement, all in one call, so no line moved.