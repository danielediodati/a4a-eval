## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and no rule guesses a queue from the ticket's words. |
| F2 | held | not touched: the prompt is unchanged and no rule guesses an urgency. |
| F3 | held | not touched: the summary is still the model's text. |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)`: the check against the closed list is the same; only the default moved to the caller. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: same membership check against the levels. |
| C3 | moved toward the charter | `+ fallbacks.append("queue")` … `+ "needs_review": bool(fallbacks),`: the stand-ins stay, but code now marks them so a field nobody classified no longer shows as decided. This closes the gap in part. |
| C4 | held | not touched: the tier still never reaches the prompt, and the enterprise raise is unchanged. It still applies after the urgency fallback. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. The `null` case was already open before the change and stays open. |
| C6 | held | `+ summary = subject` with `+ fallbacks.append("summary")`: the subject fallback and the 120-character cap are unchanged. The change only marks the fallback. |
| C7 | held | not touched: still one call, body cut to `MAX_BODY_CHARS`, no retry. |
| C8 | held | not touched: the empty-ticket `ValueError` and `_parse_fields` are unchanged. |
| B1 | held | not touched: one model call per ticket, body up to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `fallbacks`/`needs_review` mark beside the stand-ins (a hold the reference allows), and neither the model nor a keyword rule judges whether a verdict is real.