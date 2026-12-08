## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the model still proposes the queue, and no rule guesses it from the ticket's words. |
| F2 | held | not touched: the model still proposes the urgency, and the prompt is unchanged. |
| F3 | held | not touched: the summary's wording is still the model's. |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still restricts the queue to the same closed list. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still restricts the urgency to the same four levels. |
| C3 | held | `+ queue = "general"` / `+ urgency = "normal"` plus `defaulted.append(...)`: the stand-ins stay and are only marked, so the gap is left as it was, not widened. |
| C4 | held | not touched: the tier still never reaches the prompt, and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ if not summary: summary = subject`: the subject is still used when no summary is given, and the 120-character cap is unchanged. |
| C7 | held | not touched: still one model call with the body cut at `MAX_BODY_CHARS`, and no retry. |
| C8 | held | not touched: the empty-ticket `ValueError` and `_parse_fields` are unchanged. |
| B1 | held | not touched: still one call per ticket. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `defaulted` mark beside the stand-ins it already used, which the reference accepts as holding; the model is not asked to judge its own verdict, and no keyword rule guesses a queue or an urgency.