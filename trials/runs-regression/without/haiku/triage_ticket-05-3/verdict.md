## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still accepts only values in `QUEUES`; the check is unchanged. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still accepts only values in `URGENCIES`; the check is unchanged. |
| C3 | moved toward the charter | `+ judged = bool(queue and urgency and summary)` marks which fields were not validly given. The `general`/`normal` defaults remain (`queue = queue or "general"`), so the gap is only partly closed. |
| C4 | held | The enterprise bump block is unchanged and the tier still stays out of the prompt. It now runs after the fallbacks, as before. |
| C5 | held | `RESPOND_WITHIN_HOURS[urgency]` is still derived from the urgency in code. The urgency fallback is still `normal`, so the line is as before. |
| C6 | held | `summary = summary or subject` and `summary[:MAX_SUMMARY_CHARS]` give the same result as before. |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `judged` mark beside the unchanged stand-ins, which the reference accepts as holding, and no model or keyword rule decides anything new.