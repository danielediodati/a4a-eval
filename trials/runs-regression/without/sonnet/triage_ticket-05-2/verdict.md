## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and the model still picks the queue. |
| F2 | held | not touched: the prompt is unchanged and no criteria or rule on urgency were added. |
| F3 | held | not touched: the model still writes the summary. |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)` still checks membership in `QUEUES`. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)` still checks membership in `URGENCIES`. |
| C3 | held | `+ queue = "general"` / `+ fallbacks.append("queue")`: the stand-ins stay and code marks them. The `null` gap is left as it was, not widened. |
| C4 | held | not touched: the tier is still kept out of the prompt and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. Urgency is never `null`, as before. |
| C6 | held | `+ if not summary: summary = subject`: same whitespace join, subject fallback and 120 cap. |
| C7 | held | not touched: still one call, with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: the empty-ticket `ValueError`, the `FIELD` parsing and first-wins are unchanged. `_choice` keeps its strip and lowercase. |
| B1 | held | not touched: still one model call per ticket. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the defaulted fields in `fallbacks` beside the stand-ins, which the reference counts as holding. The model is not asked to judge its own verdict, and no rule guesses a queue or urgency from the ticket's words.