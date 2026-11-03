## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched; the model still picks the queue. |
| F2 | held | not touched; the model still judges urgency, with no criteria added in code or prompt. |
| F3 | held | not touched; the summary is still the model's text. |
| C1 | held | `_choice(fields.get("queue"), QUEUES)` still accepts only the five queues. |
| C2 | held | `_choice(fields.get("urgency"), URGENCIES)` still accepts only the four levels. |
| C3 | held | `queue = queue or "general"` and `urgency = urgency or "normal"` keep the stand-ins, and `verdict = "model" if queue and urgency and summary else "fallback"` is a mark set by code. The gap stays as it was, now flagged. |
| C4 | held | The prompt is unchanged, so the tier still never reaches the model, and the enterprise raise block is unchanged. |
| C5 | held | `RESPOND_WITHIN_HOURS[urgency]` is unchanged and still computed by code. |
| C6 | held | `summary = summary or subject` and `[:MAX_SUMMARY_CHARS]` still give a one-line summary of at most 120 characters, with the subject as the fallback. |
| C7 | held | not touched; the body cap, the single call and the absence of retries are unchanged. |
| C8 | held | not touched; the `ValueError` check and the parsing are unchanged. |
| B1 | held | not touched; still one call per ticket with the body cut to the cap. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: code only marks the stand-ins with a verdict flag it sets itself, and the model is not asked to judge its own answer or to guess a queue or urgency.