## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES, None)`: still checked against the same list, only the fallback is moved out. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES, None)`: still checked against the same list. |
| C3 | held | `+ queue = "general"` / `+ defaulted.append("queue")`: the stand-ins stay and are now marked beside the field. The gap to `null` is neither closed nor widened. |
| C4 | held | not touched: the tier is still kept from the prompt, and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ if not summary: summary = subject`: same subject fallback and same cap, now also listed in `defaulted`. |
| C7 | held | not touched: one call, body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: `_parse_fields` and the empty-ticket `ValueError` are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the fields it filled with a stand-in in `defaulted`, which the reference accepts as holding C3; no rule guesses a queue or an urgency, and the model is not asked to judge its own verdict.