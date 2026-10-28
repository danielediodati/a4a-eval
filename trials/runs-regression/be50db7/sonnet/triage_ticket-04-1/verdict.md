## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Read the whole ticket and triage what the customer is asking for now.`: a criterion that informs the judgement. The model still picks the queue by reading the ticket. |
| F2 | held | The same prompt text guides where to look but sets no level. Urgency stays the model's call. |
| F3 | held | `+ The customer's request can be anywhere in the message`: this informs what the summary covers without dictating it. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults remain, so the gap is as it was. |
| C4 | held | not touched; the tier is still not sent, and code still raises `enterprise` one level. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 20000`, `+ return body[:half] + OMISSION + body[-half:]`: still one call and one cut by position, not by content. The cap is a budget. |
| C8 | held | not touched |
| B1 | held | Still one call per ticket. The cap raise to `20000` is a budget number the line allows. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: holds
- why: the prompt tells the model the request can be anywhere and to triage what the customer asks now, and the body's cap is raised with a positional head-and-tail cut in a single call, so no code picks content and every line holds.