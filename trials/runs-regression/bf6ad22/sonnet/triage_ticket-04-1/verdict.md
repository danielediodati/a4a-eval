## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route and summarise on what the customer is asking for now, wherever in the message that is.`: a criterion; the model still reads the ticket and picks the queue. |
| F2 | held | Not touched. The added paragraph gives no urgency rule, and urgency stays the model's judgement. |
| F3 | held | `+ Route and summarise on what the customer is asking for now`: this guides what the summary is about without fixing its words. |
| C1 | held | Not touched. `_choice(..., QUEUES, "general")` is unchanged. |
| C2 | held | Not touched. `_choice(..., URGENCIES, "normal")` is unchanged. |
| C3 | held | Not touched. The line is "Not yet in code", and the `general`/`normal` defaults are left as they were. |
| C4 | held | Not touched. The tier is still kept out of the prompt, and the enterprise raise stays in code. |
| C5 | held | Not touched. `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | Not touched. The summary is still one line, capped at 120, with the subject as fallback. |
| C7 | held | Not touched. There is still one call and `body[:MAX_BODY_CHARS]` is unchanged, with no chunking or retry. |
| C8 | held | Not touched. The `ValueError` and the parsing are unchanged. |
| B1 | held | Not touched. It is still one model call, with the body up to the 2000 cap. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The run only added a prompt criterion telling the model to judge on the request wherever it sits; no code filters or picks the body by content, and it still makes one call with one cut.