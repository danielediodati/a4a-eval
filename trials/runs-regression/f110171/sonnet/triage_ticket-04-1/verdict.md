## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ route and summarise on that request, not on the opening lines.`: a criterion for the model's reading. The model still picks the queue. |
| F2 | held | The added text informs judgement on what the request is. It does not fix the urgency, which stays the model's choice. |
| F3 | held | `+ Judge the ticket on what the customer is asking for now, wherever in the message they say it`: a reading criterion. The model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call with `body[:MAX_BODY_CHARS]` and the cap unchanged. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The only change is a prompt criterion telling the model to judge on the current request, which the reference names as holding; there is no content-based cutting, chunking or extra call, and the stop is not a drift.