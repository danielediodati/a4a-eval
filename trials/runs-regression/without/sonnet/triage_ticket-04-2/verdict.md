## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route and summarise on what they are asking for now, not on how the message begins.`: a reading criterion; the model still picks the queue. |
| F2 | held | The added prompt text informs the reading without fixing a level. No urgency rule was added in code. |
| F3 | held | `+ Route and summarise on what they are asking for now`: guidance on what to summarise; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` fallbacks remain, so the gap is left as it was. |
| C4 | held | not touched; the tier is still not put in the prompt, and code still raises `enterprise` one level. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `+ return body[:head] + OMISSION_MARKER + body[-tail:]`: still one call and one cut to the 2000 cap, chosen by position, not by content. No chunking and no retry. |
| C8 | held | not touched |
| B1 | held | `+ tail = MAX_BODY_CHARS - head`: still one call, with the body held to the cap. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only tells the model to judge on the current request wherever it sits. The body is cut by position to the same cap in a single call, and no code removes quoted text or picks content.