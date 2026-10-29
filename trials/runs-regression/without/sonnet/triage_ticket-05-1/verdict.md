## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `+ return value if value in allowed else None`: the closed list is still checked; only the fallback moves out of `_choice`. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: membership still checked by code against the same levels. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay, now marked by code in `+ "defaulted": defaulted`; the gap to `null` is left as it was. |
| C4 | held | not touched: the tier still stays out of the prompt, and code still raises `enterprise` one level, capped at `urgent`. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged, and the `null` part was already unmet before the change. |
| C6 | held | `+ summary = summary or subject`: still the subject when the model gives none, still collapsed to one line and cut to 120 characters. |
| C7 | held | not touched: still one call, the body cut to `MAX_BODY_CHARS`, no retry. |
| C8 | held | not touched: the `ValueError` check and `_parse_fields` are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the fallbacks beside the stand-ins in `defaulted`/`needs_review`, which the reference accepts as holding C3; the model is not asked to judge its own verdict, and no rule guesses a queue or an urgency from the ticket's words.