## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Read the whole ticket and triage what the customer is asking for now.` informs the model's reading. The queue is still the model's pick. |
| F2 | held | Same prompt addition. It gives no urgency criteria and fixes no level, so urgency stays the model's judgement. |
| F3 | held | The prompt points the model to the current request without dictating the summary. Shaping is not touched. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the code still puts `general` and `normal`. The gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `-MAX_BODY_CHARS = 2000` `+MAX_BODY_CHARS = 20000` raises the budget. `+ return body[:half] + OMISSION + body[-half:]` is one fixed cut by position, not by content. Still one call, no chunking. |
| C8 | held | not touched |
| B1 | held | Still one model call. The body cap is raised, which the line allows as a budget. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap is raised and cut by position only, not by content, with one call and no chunking; the prompt only tells the model the request can sit anywhere, so F1–F3 and C7 hold.