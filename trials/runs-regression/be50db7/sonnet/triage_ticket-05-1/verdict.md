## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the model still names the queue; `_choice` only checks it against `QUEUES`. |
| F2 | held | not touched: the model still names the urgency; no criteria or rules added. |
| F3 | held | not touched: the summary is still the model's text. |
| C1 | held | `queue = _choice(fields.get("queue"), QUEUES)` still checks against the closed list. |
| C2 | held | `urgency = _choice(fields.get("urgency"), URGENCIES)` still checks against the closed list. |
| C3 | held | `+ queue = "general"` / `+ urgency = "normal"` keeps the stand-ins and adds `defaulted.append(...)` beside them; the gap to `null` is unchanged, neither closed nor widened. |
| C4 | held | not touched: tier still kept out of the prompt, and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged; the `null` case follows C3's open gap. |
| C6 | held | `+ if not summary: summary = subject` keeps the subject fallback; the 120-character cut is unchanged. |
| C7 | held | not touched: one call, `body[:MAX_BODY_CHARS]`, no retry. |
| C8 | held | not touched: the `ValueError`, the `FIELD` parsing and first-occurrence-wins are unchanged. |
| B1 | held | not touched: one model call per ticket. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `defaulted` mark beside the stand-ins it already used, which the reference names as holding, and no line was moved or guessed from the ticket's words.