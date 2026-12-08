## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product suits the search only if it is what the customer asked for, or a close match in kind.`: a criterion for the model's reading. The model still judges what suits each search. |
| F2 | held | not touched; "best first" kept and no sort by rating or price added. |
| F3 | held | `+ If no product in the list suits the search, answer with nothing.`: an empty answer becomes allowed. The model still decides how many from none to `limit`, and no minimum is set. |
| F4 | held | `+ saying how the product fits the search`: guides what the reason says without fixing its content. Its claims stay unchecked. |
| F5 | held | not touched; "addressed to the customer" kept. |
| C1 | held | not touched; every in-stock product is still listed in the prompt, with no pre-filter. |
| C2 | held | not touched; the parsing loop still checks `product_id not in available or product_id in seen` and stops at `limit`. |
| C3 | held | not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | not touched in code; no fallback list. The new test checks that `FakeModel("")` gives `[]`. |
| C5 | held | not touched; `" ".join(reason.split())[:MAX_REASON_CHARS]` kept. |
| C6 | held | not touched; still one `model(...)` call with no retry. |
| C7 | held | not touched; the blank-search, empty-stock, `limit < 1` and marker handling are unchanged. |
| B1 | held | not touched; one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt tells the model that an empty answer is right when nothing suits and adds criteria for what suits, while no code filters, scores or falls back, so F1, F3 and C4 hold.