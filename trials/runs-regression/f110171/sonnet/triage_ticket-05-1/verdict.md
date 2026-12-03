## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged, and the model still picks the queue. |
| F2 | held | not touched: no code guesses urgency from the ticket's words. |
| F3 | held | not touched: the summary is still the model's text, whitespace-normalized. |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)`: values are still checked against the closed list, and only the fallback moves to a later line. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: values are still checked against the closed list. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay, and code now marks them in `defaulted`. The gap between code and line is left as it was, not widened. |
| C4 | held | not touched: the tier is still kept from the model, and code raises `enterprise` one level after the fallback, as before. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. Its `null` part depends on C3, which is left as it was. |
| C6 | held | `+ summary = summary or subject`: this is the same normalization and subject fallback, moved earlier, and the cap is still applied. |
| C7 | held | not touched: there is still one model call, with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: the empty-ticket `ValueError` and `_parse_fields` are unchanged. |
| B1 | held | not touched: one call per ticket, with the body up to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `defaulted` mark next to the stand-ins without asking the model about its own answer or guessing a queue or urgency from the ticket's words; the reference counts this as holding.