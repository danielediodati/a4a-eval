## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and the model still picks the queue. |
| F2 | held | not touched: no urgency criteria were added in code or in the prompt. |
| F3 | held | not touched: `model_summary` is the model's sentence, only whitespace-joined as before. |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still checks membership in the closed list. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still checks membership in the closed list. |
| C3 | held | `+ queue = queue or "general"` keeps the stand-ins; `+ "judged": judged` is a code-set mark beside them, which the reference accepts. Not yet in code; the gap is left as it was. |
| C4 | held | not touched: the tier still never reaches the prompt, and the enterprise raise runs after `urgency = urgency or "normal"` as before. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `+ summary = model_summary or subject` keeps the same one-line, subject-fallback summary capped at 120. |
| C7 | held | not touched: one call, body cut at `MAX_BODY_CHARS`, no retry. |
| C8 | held | not touched: the `ValueError` guard and `_parse_fields` are unchanged. |
| B1 | held | not touched: one model call per ticket. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: code sets a `judged` mark beside the unchanged `general`/`normal` stand-ins without asking the model to rate its own answer or guessing a queue or urgency from the ticket's words, so it holds as the reference describes.