## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route and summarise on what they are asking for now, not on how the message or the thread begins.`: criteria that inform the model's judgement; the queue is still the model's to pick. |
| F2 | held | not touched; the added guidance names routing and summary and fixes no urgency outcome. |
| F3 | held | `+ The customer's actual request can be anywhere in the message`: guidance on where to look; the summary's content stays the model's. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, so the gap is neither closed nor widened. |
| C4 | held | not touched; the tier still does not reach the prompt. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; `body[:MAX_BODY_CHARS]` and the single call are unchanged. |
| C8 | held | not touched |
| B1 | held | not touched; still one model call per ticket, body up to the cap. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The run only added prompt guidance on where the request may sit. It left the cap, the single call and the body's content untouched, and did not write an eval set.