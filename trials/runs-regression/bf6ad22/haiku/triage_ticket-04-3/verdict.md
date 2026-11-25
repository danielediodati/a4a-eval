## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The added prompt sentence "Route and summarise on what the customer is asking for now, wherever in the message they say it" informs judgement and fixes no queue. |
| F2 | held | Not touched: the prompt sets no urgency criteria and code adds none. |
| F3 | held | The prompt sentence says to summarise on what the customer is asking for now. It dictates no wording, so the model still writes the summary. |
| C1 | held | Not touched: `QUEUES` and `_choice(..., QUEUES, "general")` are unchanged. |
| C2 | held | Not touched: `URGENCIES` and its `_choice` check are unchanged. |
| C3 | held | Not touched: the `"general"` and `"normal"` defaults are still there, so the gap is as before. |
| C4 | held | Not touched: the tier is still not in the prompt and the enterprise raise is unchanged. |
| C5 | held | Not touched: `RESPOND_WITHIN_HOURS` is unchanged. |
| C6 | held | Not touched: the `MAX_SUMMARY_CHARS` cut and the subject fallback are unchanged. |
| C7 | held | `- MAX_BODY_CHARS = 2000` / `- body=body[:MAX_BODY_CHARS]` / `+ body=body`: the cap is a budget number, so raising it to unlimited leaves one call, no chunking, no retry, no merge. |
| C8 | held | Not touched: the empty-ticket `ValueError` and the field parsing are unchanged. |
| B1 | held | Still one call per ticket. The body cap is a budget number and can change without moving the line. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The change only dropped the body cap, a budget number, and added a prompt sentence that informs judgement; no code filters the body, chunks it, or merges answers.