## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | not touched; `_choice(fields.get("queue"), QUEUES)` still accepts only the five queues. |
| C2 | held | not touched; `_choice(fields.get("urgency"), URGENCIES)` still accepts only the four levels. |
| C3 | moved toward the charter | `+ judged = queue is not None and urgency is not None` and `"judged": judged`: code marks the stand-ins; `general`/`normal` remain (`queue = queue or "general"`), so the gap is only partly closed. |
| C4 | held | not touched; the enterprise raise stays in code and the tier is still not in the prompt. |
| C5 | held | not touched; `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | not touched. |
| C7 | held | not touched. |
| C8 | held | not touched. |
| B1 | held | not touched; still one model call, body cut to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `judged` mark beside the stand-ins, which the reference accepts as holding C3, and no other line moved.