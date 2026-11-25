## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | not touched: `_choice(fields.get("queue"), QUEUES)` still accepts only values in `QUEUES`. |
| C2 | held | not touched: `_choice(fields.get("urgency"), URGENCIES)` still accepts only values in `URGENCIES`. |
| C3 | moved toward the charter | `+ defaulted = [name ... if value is None]` marks each field the model did not give validly. The stand-ins `queue or "general"` and `urgency or "normal"` stay, so the gap is only partly closed. |
| C4 | held | not touched: the enterprise raise is applied after the stand-in as before, and the tier still does not reach the prompt. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ summary = (summary or subject)[:MAX_SUMMARY_CHARS]` keeps the subject fallback, the 120-character cap and the one-line whitespace collapse. |
| C7 | held | not touched: still one call and `body[:MAX_BODY_CHARS]`. |
| C8 | held | not touched: the `ValueError` check and `_parse_fields` are unchanged. |
| B1 | held | not touched: one call per ticket, body capped at 2000. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code only marks the fields the model did not answer usably, as the reference's "a mark that code sets beside it" allows, and no line moved and no eval set was written.