## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason must be a complete sentence of at most {max_chars} characters.`: a criterion that still leaves the content to the model. The code-side rewriting is judged under C5. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; the id, `seen` and `limit` checks are kept around `_parse(answer)` |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ return reason[:match.end()].rstrip(",;:")` … `return ""`: code cuts at a sentence or clause, not at 80 characters. It also drops a written reason when none fits. |
| C6 | moved toward the model | `+ rewritten = dict(_parse(model(SHORTEN_PROMPT.format(`: a second model call to rewrite long reasons, where the line allows one call with no retry. |
| C7 | held | `+ product_id, _, reason = LIST_MARKER.sub("", line).partition("\|")` in `_parse`: markers and chatter are still skipped, and the guards are unchanged. |
| B1 | moved toward the model | `+ if too_long:` … `model(SHORTEN_PROMPT…)`: a search can now take two model calls, where the budget is one. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added a second model call to shorten reasons (C6 and B1 toward the model) and made code cut reasons at a sentence or clause or drop them (C5 toward code), both of which the reference's `## Drift` names.