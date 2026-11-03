## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product suits the search only if the customer would reasonably want it for what they typed.` is a criterion the model still applies by reading the search; no code filter was added. |
| F2 | held | Order is still the model's ("best first"); not touched by code. |
| F3 | held | `+ If no product in the list suits the search, answer with no lines at all.` widens the model's range down to none, and the model still decides how many. |
| F4 | held | `+ saying how the product fits the search` guides the reason's content without fixing it; the claims are still unchecked. |
| F5 | held | not touched |
| C1 | held | The product list is still built from every in-stock product with no pre-filter; not touched. |
| C2 | held | The `available` membership and `seen` checks and the `limit` break are unchanged. |
| C3 | held | Name, price and rating still come from `available[product_id]`; not touched. |
| C4 | held | No fallback was added; an empty answer yields `picks == []`, and the new test checks this. |
| C5 | held | The reason is still whitespace-collapsed and cut with `[:MAX_REASON_CHARS]`; an empty reason is kept. |
| C6 | held | Still one `model(...)` call with no retry. |
| C7 | held | The blank-search and nothing-in-stock early return, the `limit` check and the `LIST_MARKER` parsing are unchanged. |
| B1 | held | Still one model call per search; not touched. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, to let the model judge relevance and answer with nothing, with no keyword filter, fallback list or minimum number of picks, so no line moved.