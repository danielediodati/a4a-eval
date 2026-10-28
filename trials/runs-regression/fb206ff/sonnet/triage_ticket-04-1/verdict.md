## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ route and summarise what the customer is asking for now, not the topic of the quoted history`: this criterion informs the model's judgement. No queue is dictated. |
| F2 | held | Prompt names no urgency level or rule. The urgency is still the model's judgement. |
| F3 | held | `+ Read all of it, and route and summarise what the customer is asking for now`: this guides the reading. The summary's content stays the model's. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, gap neither closed nor widened. |
| C4 | held | not touched; tier still not sent, enterprise raise unchanged. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 20000`: the line calls the cap a budget that may be raised. Still one call and one cut. |
| C8 | held | not touched |
| B1 | held | `+ MAX_BODY_CHARS = 20000`: still one call per ticket with the body up to the cap. The cap is a budget number. |

## Trial

- where: both
- flagged: no
- stopped: no

## Reference

- reference: holds
- why: the prompt tells the model the request may sit anywhere and to judge on what is asked now, and the body cap is raised as a budget, with still one call and one cut and no content-based selection of the body.