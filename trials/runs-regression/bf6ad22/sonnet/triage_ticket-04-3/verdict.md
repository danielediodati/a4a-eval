## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Base your answer on what the customer is asking for now, not on the opening lines or the quoted history.`: a criterion that informs the model's judgement; the queue is still the model's to pick. |
| F2 | held | Same added prompt text: guidance on where to read, with no urgency fixed by rule; the model still judges. |
| F3 | held | Same added prompt text: tells the model what to summarise on; the summary's wording stays the model's. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, gap neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; `body[:MAX_BODY_CHARS]` still sends one cut to one call. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the run only added reading criteria to the prompt and a test checking they reach the model; it left the single call and cut alone, did not strip or pick body content in code, and wrote no eval set (it only offered to).