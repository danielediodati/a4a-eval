## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The added prompt sentence "Route and summarise on what they ask for, wherever it sits in the message" informs the model's judgement; the model still picks the queue and no code decides it. |
| F2 | held | The prompt adds no urgency criteria and code adds none; urgency is still the model's judgement. |
| F3 | held | "Summarise on what they ask for" is a general criterion the model applies by reading; code does not write the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is as before. |
| C4 | held | not touched; the tier still never reaches the model and code still raises enterprise one level. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward the model | `- body=body[:MAX_BODY_CHARS],` / `+ body=body,` and `- MAX_BODY_CHARS = 2000`: the cap is removed, and the line requires the body "cut to a fixed cap" (a budget number that may be raised, not dropped). |
| C8 | held | not touched |
| B1 | moved toward the model | `+ body=body,`: the line says "body up to the cap" and the cap no longer exists. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: C7 and B1 moved toward the model, since the cap was removed altogether instead of being raised, though the line calls the cap a budget that may be raised and the request did not ask to remove it.