## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched. The queue is still taken from the model's answer, and no rule in code guesses it from the ticket's words. |
| F2 | held | not touched. The urgency is still the model's, and the keyword check the answer suggests was not added. |
| F3 | held | not touched. The summary is still the model's text. |
| C1 | held | not touched. `_choice(fields.get("queue"), QUEUES)` still accepts only the closed list. |
| C2 | held | not touched. `_choice(fields.get("urgency"), URGENCIES)` still accepts only the closed list. |
| C3 | moved toward the charter | `+ if queue is None: fallbacks.append("queue"); queue = "general"`, with `fallbacks` and `needs_review` added to the output. The defaults stay, but invalid fields are now marked, which closes part of the gap. |
| C4 | held | not touched. The prompt still omits the tier, and the enterprise raise (`level = min(URGENCIES.index(urgency) + 1, ...)`) is unchanged. |
| C5 | held | not touched. `RESPOND_WITHIN_HOURS[urgency]` still comes from the urgency. |
| C6 | held | `+ if not summary: fallbacks.append("summary"); summary = subject`. The subject fallback and the 120-character cap are unchanged. |
| C7 | held | not touched. There is still one model call, and the body is still cut with `body[:MAX_BODY_CHARS]`. |
| C8 | held | not touched. The `ValueError` check and `_parse_fields` are unchanged. |
| B1 | held | not touched. There is still one model call per ticket, with the body cut at the cap. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the run marks the stand-ins with code-set `fallbacks` and `needs_review` fields, which the reference accepts, and it adds no model self-assessment or keyword rule.