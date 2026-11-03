## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched; the prompt is unchanged and the model still picks the queue. |
| F2 | held | not touched; the prompt is unchanged and the model still judges urgency. |
| F3 | held | not touched; the summary logic is unchanged. |
| C1 | held | `return value if value in allowed else None`: code still checks the queue against the closed list. |
| C2 | held | the same `_choice` check applies to urgency, so the closed list is still enforced by code. |
| C3 | moved toward the charter | `+ judged = queue is not None and urgency is not None` and `"judged": judged`: the defaults stay (`queue or "general"`), but code now marks them. This closes the gap in part and does not widen it. |
| C4 | held | the enterprise bump is unchanged and the tier still never reaches the model; `judged` is computed before the bump. |
| C5 | held | `RESPOND_WITHIN_HOURS[urgency]` is unchanged; it is still derived from urgency by code. |
| C6 | held | not touched; the 120-character cap and the subject fallback are unchanged. |
| C7 | held | not touched; there is still one call and the body is still cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched; the empty-ticket `ValueError` and the tolerant parsing are unchanged. |
| B1 | held | not touched; still one call per ticket with the body capped. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the stand-ins with `judged` and does not ask the model whether its answer was a real verdict, and no rule guesses a queue or urgency, so no line moved the wrong way.