## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and the model still picks the queue; no rule guesses it from the ticket. |
| F2 | held | not touched: the model still picks the urgency; no criteria or rule were added. |
| F3 | held | not touched: the summary is still the model's text. |
| C1 | held | `+ return value if value in allowed else None`: membership in `QUEUES` is still checked by code. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)`: membership in `URGENCIES` is still checked by code. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay, so the gap is unchanged. `+ judged = queue is not None and urgency is not None and bool(summary)` only marks them in code. |
| C4 | held | not touched: the tier stays out of the prompt, and code still raises `enterprise` one level, up to `urgent`. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` still comes from the urgency. |
| C6 | held | `+ summary = summary or subject`: still one line, capped at 120, and the subject is used when the model gives no summary. |
| C7 | held | not touched: one call, body cut to `MAX_BODY_CHARS`, no retry. |
| C8 | held | not touched: the `ValueError` before the call and `_parse_fields` are unchanged. |
| B1 | held | not touched: still one model call per ticket, with the body up to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `judged` mark beside the stand-ins, which the reference accepts as holding C3; the model is not asked to judge its own answer, and no code guesses a queue or urgency from the ticket's words.