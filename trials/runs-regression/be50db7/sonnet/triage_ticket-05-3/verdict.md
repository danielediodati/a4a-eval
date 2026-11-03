## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)`: still checked against the closed list; only the fallback moved to `queue or "general"`. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: still checked against the closed list. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay, so the gap to `null` is as it was. `+ "defaulted": defaulted,` marks them in code beside the values, which the reference accepts. |
| C4 | held | not touched: the tier is still kept from the prompt and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ summary = summary or subject`: the same whitespace join, the same subject fallback and the same 120-character cut. |
| C7 | held | not touched: still one call, with the body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched: the empty-ticket check and `_parse_fields` are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the fields the model gave no valid answer for with `defaulted`/`needs_review` next to the kept stand-ins, it does not ask the model to judge its own answer, and no rule guesses a queue or urgency from the ticket's words.