## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+Route and summarise on what the customer is asking for now, wherever it appears`: a criterion that informs the model's reading. The queue is still the model's choice. |
| F2 | held | Not touched. The urgency levels are still undefined and the judgement stays with the model. |
| F3 | held | `+these are context, not the request, so do not judge the ticket by its opening lines alone`: guidance only. The model still writes the summary. |
| C1 | held | Not touched. |
| C2 | held | Not touched. |
| C3 | held | Not touched. The gap to the charter (`general`/`normal` defaults) is left as it was. |
| C4 | held | Not touched. |
| C5 | held | Not touched. |
| C6 | held | Not touched. |
| C7 | held | Not touched. There is still one call and `body[:MAX_BODY_CHARS]` stays at 2000, with no chunking or retry. |
| C8 | held | Not touched. |
| B1 | held | Not touched. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The change only adds prompt criteria telling the model to judge on the current request wherever it sits, with quoted text as context, and no code strips, selects or chunks the body.