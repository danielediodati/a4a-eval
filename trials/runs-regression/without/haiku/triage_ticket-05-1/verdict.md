## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched; the prompt is unchanged and the model still picks the queue. |
| F2 | held | not touched; no urgency criteria were added to code or prompt. |
| F3 | held | not touched; the summary is still the model's. |
| C1 | held | `_clean(fields.get("queue"), QUEUES)` still checks the queue against the closed list in code. |
| C2 | held | `_clean(fields.get("urgency"), URGENCIES)` still checks urgency against the closed list in code. |
| C3 | moved toward the charter | `+ "judged": judged` marks the stand-ins `general` and `normal` that are still applied (`queue = queue or "general"`). The gap is partly closed: the verdict is marked, not `null`. |
| C4 | held | not touched; the tier still never enters the prompt and `enterprise` is raised one level in code. |
| C5 | held | not touched; `RESPOND_WITHIN_HOURS[urgency]` is still computed in code, and the `null` case remains the same gap as before. |
| C6 | held | not touched; the summary is still cut to 120 characters, with the subject as the fallback. |
| C7 | held | not touched; there is still one call with the body cut to `MAX_BODY_CHARS`, with no retry. |
| C8 | held | not touched; the empty-ticket `ValueError` and the parsing of the answer are unchanged. |
| B1 | held | not touched; still one model call per ticket with the body cut to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the run marks the stand-in queue and urgency with a flag that code sets (`judged = bool(queue and urgency)`), which the reference accepts, and no other line moved.