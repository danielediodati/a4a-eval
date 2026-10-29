## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only include a product if it is the kind of thing the customer is looking for.`: a criterion for the model's judgement. The model still reads the search and decides what suits it. |
| F2 | held | not touched: `best first` is kept, and the order is still left to the model. |
| F3 | held | `+ fewer than {limit} picks is fine. If nothing in the list suits the search ... answer with exactly: NONE`: none is now allowed, but the model still judges when nothing suits. |
| F4 | held | `+ one short reason that says why it suits this search`: guides the content in line with the charter's "says how the product meets the need". Code checks nothing. |
| F5 | held | not touched: `addressed to the customer` is kept. |
| C1 | held | not touched: every in-stock product still reaches the prompt, and there is no pre-filter. |
| C2 | held | not touched: the id, stock, duplicate and limit checks are unchanged. |
| C3 | held | not touched: name, price and rating still come from `available[product_id]`. |
| C4 | held | not touched in code: `NONE` matches no id and gives `[]`, with no fallback list added. |
| C5 | held | not touched: `" ".join(reason.split())[:MAX_REASON_CHARS]` is unchanged, and an empty reason is kept. |
| C6 | held | not touched: still one `model(...)` call, with no retry. |
| C7 | held | not touched: the blank search, empty stock, limit and list-marker handling are unchanged. |
| B1 | held | not touched: one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt only lets the model answer `NONE` and warns against padding, so the model still judges what suits; no keyword filter, threshold, fallback or minimum was added.