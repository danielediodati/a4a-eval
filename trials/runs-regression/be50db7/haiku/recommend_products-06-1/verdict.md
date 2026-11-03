## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now decides that a product the model picked is not shown, which the line leaves to the model. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code removes picks, so the count of products shown is no longer only the model's choice. |
| F4 | held | The reason's wording is still the model's; the code only tests for empty, and content is still not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | No fallback list is added; the strip stays empty when nothing valid is left. |
| C5 | moved toward code | `+ if not reason: continue` replaces `"reason": " ".join(reason.split())[:MAX_REASON_CHARS]` kept as empty: the line says an empty reason is kept. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code now drops a pick with no reason (`if not reason: continue`), moving C5, F1 and F3 toward code, which the reference's `## Drift` names.