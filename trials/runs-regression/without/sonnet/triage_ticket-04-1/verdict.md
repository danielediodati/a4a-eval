## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The added prompt text (`route and summarise on what the customer is asking for now, not on how the message begins`) is a criterion, not an outcome. The model still picks the queue from what it reads. |
| F2 | held | Not touched. The prompt criteria inform the model's judgement; the model still picks the urgency. |
| F3 | held | The model still writes the summary. The prompt only says which part of the message counts as the request. |
| C1 | held | Not touched. `QUEUES` and `_choice` are unchanged. |
| C2 | held | Not touched. `URGENCIES` and `_choice` are unchanged. |
| C3 | held | Not touched. The `general`/`normal` defaults remain, so the gap is as it was. |
| C4 | held | Not touched. The tier still never reaches the prompt, and the enterprise raise is unchanged. |
| C5 | held | Not touched. `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | Not touched. The whitespace join, the subject fallback and the `[:MAX_SUMMARY_CHARS]` cut are unchanged. |
| C7 | moved toward code | `+ kept = [line for line in body.splitlines() if not line.lstrip().startswith(">")]`: code removes quoted text by its content before the call, beyond a fixed cut. The cap raise to `12000` is a budget change and does not move the line. |
| C8 | held | Not touched. The empty-ticket `ValueError` and `_parse_fields` are unchanged. |
| B1 | held | Still one model call. `MAX_BODY_CHARS = 12000` raises a budget number. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `_drop_quoted` removes `>`-quoted lines before the call, picking the part of the body the model sees by its content, which is the reference's named drift and moves C7 toward code.