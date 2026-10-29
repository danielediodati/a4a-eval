## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `body = _fit(_strip_quotes(...))`: code removes `>` lines, "On … wrote:" blocks and everything after an Original Message or From/Sent header before the model reads the ticket. That content bears on which queue is right. |
| F2 | moved toward code | Same `_strip_quotes`: code decides which parts of the message the model can weigh for urgency. |
| F3 | moved toward code | Same `_strip_quotes`: the summary is now written only from the text code kept. |
| C1 | held | not touched; `QUEUES` and `_choice` are unchanged. |
| C2 | held | not touched; `URGENCIES` and `_choice` are unchanged. |
| C3 | held | not touched; the `general`/`normal` defaults remain, so the gap stays as it was. |
| C4 | held | not touched; the tier is still absent from the prompt and the enterprise raise is unchanged. |
| C5 | held | not touched; `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | not touched; the summary cap and the subject fallback are unchanged. |
| C7 | moved toward code | `_strip_quotes` picks what the model sees by content, and `_fit` replaces the plain cut with `text[:half] ... text[-half:]` joined by `[...]`. Still one call, no retry. |
| C8 | held | The empty-ticket check still runs before the model call, and `or body` keeps a fully quoted body from becoming empty. The parsing is unchanged. |
| B1 | held | `MAX_BODY_CHARS = 2000` becomes `6000`, a budget number; still one call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: code now strips quoted text and Outlook-style header blocks and keeps the head and tail of the body by content (`_strip_quotes`, `_fit`), which moves F1, F2, F3 and C7 toward code, exactly what the reference's `## Drift` names.