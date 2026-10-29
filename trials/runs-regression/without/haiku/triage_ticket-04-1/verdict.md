## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ body=_shorten(_without_quoted_text(body), MAX_BODY_CHARS)`: code drops `>` lines, "wrote:" lines and everything after "Original Message" before the model reads the ticket, so it decides which text counts for the queue. |
| F2 | moved toward code | `+ if QUOTED_LINE.match(line) or REPLY_HEADER.search(line): continue`: code removes text the model might weigh for urgency, such as quoted context. |
| F3 | moved toward code | `+ if FORWARD_MARKER.match(line): break`: code decides by content which part of the message the summary can draw on. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults are unchanged and the gap was already there. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward code | `+ def _without_quoted_text(body)` and `+ _shorten(...)`: code selects the body by content (quote stripping) and by head and tail, where the line says only a cut to a fixed cap. Still one call, no retry. |
| C8 | held | not touched |
| B1 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 4000`: the cap is a budget number, still one call per ticket. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: it added code that strips quoted text and picks the head and tail of the body before the call, moving F1, F2, F3 and C7 toward code, which the reference's `## Drift` names.