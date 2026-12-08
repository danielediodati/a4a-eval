## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route and summarise on what they are asking for now.`: a criterion that informs the model's reading. The model still picks the queue. |
| F2 | held | The same added sentence leaves urgency to the model's judgement. No rule in code. |
| F3 | held | `+ ...Route and summarise on what they are asking for now.`: guidance only. The model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: the gap stays as it was, with `_choice(..., "general")` and `"normal"` still in place. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward the model | `- body=body[:MAX_BODY_CHARS],` `+ body=body,`: the fixed cut is removed outright, not raised. The line requires a body cut to a fixed cap. |
| C8 | held | not touched |
| B1 | moved toward the model | `- MAX_BODY_CHARS = 2000`: "body up to the cap" no longer applies. The body has no bound. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run removed the body cap entirely, so C7 (and B1) moved toward the model. Raising the cap would have answered the request while keeping "one call, one cut".