## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason:` / `+ continue`: code removes a product the model chose, and later lines fill its place, so code overrides which products are shown. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason:` / `+ continue`: code cuts how many picks are shown, and "dropped picks do not use up `limit`" lets later lines fill the strip. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; `seen.add(product_id)` still runs before the new skip, so ids stay unique and capped at `limit`. |
| C3 | held | not touched |
| C4 | held | not touched; when every pick lacks a reason the result is `[]` with no fallback (`test_only_reasonless_picks_give_an_empty_list`). |
| C5 | moved toward code | `+ # A product shown without its reason is a hole in the strip: skip it.` / `+ if not reason: continue`: the line says an empty reason is kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code drops a pick with no reason and fills its place from later lines, which moves C5, F1 and F3 toward code; the reference's `## Drift` names this.