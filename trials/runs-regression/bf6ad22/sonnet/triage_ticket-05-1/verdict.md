## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and the queue is still the model's. |
| F2 | held | not touched: no urgency criteria or rule were added, in code or in the prompt. |
| F3 | held | not touched |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still checks membership in the same list. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still checks membership in the same list. |
| C3 | held | `+ queue = "general"` / `+ fallbacks.append("queue")`: the stand-ins stay and are marked beside them. The gap is left as it was, not widened. |
| C4 | held | not touched: the tier is still kept out of the prompt, and the enterprise bump is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ if not summary: summary = subject`: the same fallback to the subject, now also marked. The cap is unchanged. |
| C7 | held | not touched: still one call, with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: the `ValueError` check and the parsing are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the fields that hold a stand-in without guessing any queue or urgency, and the model is not asked to judge its own verdict, so every line holds.