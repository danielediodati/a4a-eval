## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code removes products the model chose as suiting the search. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code cuts how many products are shown, and later lines fill the space the model's picks left. |
| F4 | held | `+ Every line needs its reason; if a product only partly fits the search, say what it offers instead.`: guides the reason without dictating it. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; dropped picks don't count, but the result is still real, in-stock, unique and at most `limit`. |
| C3 | held | not touched |
| C4 | held | not touched; no fallback added. |
| C5 | moved toward code | `+ if not reason:` / `+ continue`: the line says an empty reason is kept; code now drops the pick. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code drops a pick with no reason and lets later lines fill its place, moving C5, F1 and F3 toward code, which the reference's `## Drift` names.