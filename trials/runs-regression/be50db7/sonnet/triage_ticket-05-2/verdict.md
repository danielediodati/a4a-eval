## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)`: still checked against the closed list; only the fallback moves to `queue or "general"`. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: still checked against the closed list. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the defaults stay, marked by `+ "unjudged": unjudged`; the gap is left as it was. |
| C4 | held | not touched: tier still kept out of the prompt, and the enterprise raise is unchanged. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ summary = summary or subject`: same whitespace folding, subject fallback and 120-character cap. |
| C7 | held | not touched: still one call, with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched: the empty-ticket `ValueError` and `_parse_fields` are unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: code marks the fields where it put a stand-in (`unjudged`, `needs_review`) without asking the model to rate its own verdict or guessing a queue or urgency from the ticket's words, which the reference counts as holding.