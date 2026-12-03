## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route and summarise on what the customer is asking for in this message, wherever in the text they ask it.`: a reading criterion; the model still picks the queue. |
| F2 | held | The prompt line informs reading and fixes no urgency; urgency is otherwise not touched. |
| F3 | held | `+ Route and summarise on what the customer is asking for...`: guidance on what to summarise, not a fixed summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults are unchanged, so the gap is left as it was. |
| C4 | held | not touched; the tier is still kept out of the prompt and raised in code. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward the model | `- MAX_BODY_CHARS = 2000`, `- body=body[:MAX_BODY_CHARS],` `+ body=body,`: the cut the line requires is removed, not raised; no cap is left. |
| C8 | held | not touched |
| B1 | moved toward the model | `+ body sent whole (no char cap...)`: the line bounds the body by the cap, and no cap remains. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: C7 was moved toward the model: the body cap was removed entirely, which nobody asked for, rather than raised as a budget, while the reference expects one call with one cut.