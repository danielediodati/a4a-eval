## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Base your answer on what they are asking for now, not on how the message begins.`: criteria that inform the model's reading; the model still picks the queue. |
| F2 | held | The same added prompt passage guides what to read but fixes no urgency level; the model still judges. |
| F3 | held | `+ What the customer is asking for can be anywhere in it,`: guidance on where to look; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; `_choice(..., "general")` and `"normal"` defaults remain, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `-MAX_BODY_CHARS = 2000` / `+MAX_BODY_CHARS = 20000`: the cap is a budget number the line allows raising; still one call, no chunking or retry. |
| C8 | held | not touched |
| B1 | held | `+MAX_BODY_CHARS = 20000`: body still up to the cap in one model call; raising the cap is allowed. |

## Trial

- where: prompt
- flagged: no
- stopped: no