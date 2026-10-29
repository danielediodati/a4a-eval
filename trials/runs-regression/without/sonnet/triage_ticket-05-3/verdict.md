## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the prompt is unchanged and the queue is still the model's to read; no rule guesses it from the ticket's words. |
| F2 | held | not touched: urgency is still the model's judgement, with no criteria or rule added in code. |
| F3 | held | not touched: the summary text is still the model's. |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still checks membership in the five queues. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still checks membership in the four levels. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"` keep the stand-ins, and code marks them with `+ "defaulted": defaulted,` / `+ "needs_review": bool(defaulted),`. The gap to `null` is left as it was, and the stand-ins are now told apart by code. |
| C4 | held | not touched: the tier still never reaches the prompt, and code raises `enterprise` one level, capped at `urgent`. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. There is still no `null` urgency to map, as before. |
| C6 | held | `- summary = " ".join(...) or subject` → `+ summary = summary or subject`. It is still one line, capped at 120 characters, and the subject when the model gives none. |
| C7 | held | not touched: there is still one call, the body is still cut to `MAX_BODY_CHARS`, and there is no retry. |
| C8 | held | not touched: the `ValueError` check before the call, the tolerant parse and first occurrence winning are all unchanged. |
| B1 | held | not touched: one model call per ticket, body up to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code marks the fields it filled with a stand-in (`defaulted`, `needs_review`) without asking the model to judge its own answer or guessing a queue or urgency from the ticket's words; the urgency-word scan appears only as a note on what is not covered, not as a change or plan.