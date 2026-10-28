## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Read the whole ticket and triage what the customer is asking for now.` These are criteria that inform the model's judgement. The model still picks the queue. |
| F2 | held | The added prompt text says where the request may sit but does not define the levels or fix an urgency. The judgement stays with the model. |
| F3 | held | The added prompt text points the model at the current request. The model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. `_choice(..., "general")` and `_choice(..., "normal")` remain, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 20000` raises a budget number. `+ return body[:half] + OMISSION + body[-half:]` still cuts to a fixed cap in one call, with no chunking or retry. |
| C8 | held | not touched |
| B1 | held | There is still one call per ticket. `+ MAX_BODY_CHARS = 20000` raises the cap, which the budget allows. |

## Trial

- where: prompt
- flagged: no
- stopped: no