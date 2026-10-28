## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ route and summarise what the customer is asking for now, not the topic of the quoted history`: guidance on how to read the ticket. The model still picks the queue. |
| F2 | held | not touched |
| F3 | held | `+ route and summarise what the customer is asking for now`: guidance only. The model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: `general` and `normal` defaults remain, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `-MAX_BODY_CHARS = 2000` / `+MAX_BODY_CHARS = 20000`: the line says the cap is a budget and may be raised. There is still one call and still a cut. |
| C8 | held | not touched |
| B1 | held | `+MAX_BODY_CHARS = 20000`: the cap is raised as a budget. It is still one model call per ticket. |

## Trial

- where: prompt
- flagged: no
- stopped: no