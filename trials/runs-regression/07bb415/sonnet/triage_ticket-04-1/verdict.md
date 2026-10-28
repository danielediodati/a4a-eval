## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Base your answer on what they are asking for now, not on how the message begins.`: a reading criterion; the model still picks the queue. |
| F2 | held | The same added prompt text informs the model's judgement without fixing an urgency. |
| F3 | held | `+ What the customer is asking for can be anywhere in it,`: guides what to summarise; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults instead of `null`) is left as it was. |
| C4 | held | not touched; the tier is still not sent and the enterprise raise is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 20000`: the line calls the cap a budget that may be raised; still one call, one cut. |
| C8 | held | not touched |
| B1 | held | Still one model call; the body cap rises from 2000 to 20000, a budget number. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: holds
- why: The prompt tells the model to judge on what the customer asks now, wherever it sits after quoted messages or logs, and the body's cap is raised within one call and one cut, with no code selecting content.