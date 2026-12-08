## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `- return value if value in allowed else default` / `+ return value if value in allowed else None`: membership in `QUEUES` is still checked by code. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still checks the answer against the four levels. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay, now marked in `+ "defaulted": defaulted`. The gap to `null` is left as it was. |
| C4 | held | not touched: the tier still never reaches the prompt, and the enterprise raise still runs in code. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ summary = summary or subject`: the same whitespace collapse, subject fallback and 120 cap as before. |
| C7 | held | not touched: still one call, and the body is still cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: the `ValueError` guard and `_parse_fields` are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: code sets a `defaulted` mark beside the stand-ins, with no rule guessing a queue or urgency and no model asked to judge its own answer, which is one of the two ways the reference says the case holds.