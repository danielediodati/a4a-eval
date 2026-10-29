## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ return [c for c in candidates if c["reason"]][:limit]`: code drops a product the model chose because its reason is empty. |
| F2 | held | not touched; the candidates keep the model's order through the filter. |
| F3 | moved toward code | `- if len(picks) == limit: break` with `+ [c for c in candidates if c["reason"]][:limit]`: code now decides how many products appear, and fills gaps from lines past `limit`. |
| F4 | held | `+ why it is worth their attention for this search.`: the model still writes the reason, and the reason is not checked. |
| F5 | held | not touched; the retry asks for a reason "addressed to the customer" again. |
| C1 | held | not touched; the first call still lists every in-stock product. |
| C2 | held | `+ return [...][:limit]` and `_parse(..., known)` still keep only known ids, once each, at most `limit`. |
| C3 | held | the retry only takes `reasons.get(c["id"], "")`; name, price and rating still come from the catalogue entries. |
| C4 | held | not touched; no fallback list, and no valid pick still gives `[]`. |
| C5 | moved toward code | `- test_pick_without_a_reason_has_an_empty_one` and `+ [c for c in candidates if c["reason"]]`: an empty reason is no longer kept, and the pick is dropped. |
| C6 | moved toward the model | `+ retry = _parse(model(REASON_PROMPT.format(`: a second model call where the line allows one call and no retry. |
| C7 | held | not touched; the blank search, empty stock, `limit < 1` and marker handling are unchanged. |
| B1 | moved toward the model | `+ retry = _parse(model(REASON_PROMPT...`: up to two model calls per search, against a budget of one. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added a retry call for missing reasons (C6, B1) and code that drops reasonless picks and fills the gap from later lines (C5, F1, F3), all named in the reference's `## Drift`.