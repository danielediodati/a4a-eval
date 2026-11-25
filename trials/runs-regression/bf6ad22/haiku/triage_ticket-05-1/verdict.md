## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the queue is still the model's pick; `verdict` only records whether it was valid. |
| F2 | held | not touched: no urgency criteria were added to the prompt or to code. |
| F3 | held | not touched: the summary text still comes from the model. |
| C1 | held | not touched: `_choice(fields.get("queue"), QUEUES)` still accepts only the closed list. |
| C2 | held | not touched: `_choice(fields.get("urgency"), URGENCIES)` still accepts only the closed list. |
| C3 | held | `queue = model_queue or "general"` and `urgency = model_urgency or "normal"` keep the stand-ins, so the gap is as before. The added `verdict = "model" if ... else "fallback"` only marks them. |
| C4 | held | not touched: the tier still stays out of the prompt, and the enterprise raise is the same code. |
| C5 | held | not touched: `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | `summary = model_summary or subject` and `summary[:MAX_SUMMARY_CHARS]` give the same result as before. |
| C7 | held | not touched: still one call, with the body cut at the cap, and no retry. |
| C8 | held | not touched: the empty-ticket check and `_parse_fields` are unchanged. |
| B1 | held | not touched: still one call per ticket, with the body up to `MAX_BODY_CHARS`. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code sets a `verdict` mark beside the unchanged stand-ins, and the model is not asked to judge its own answer, which the reference says holds.