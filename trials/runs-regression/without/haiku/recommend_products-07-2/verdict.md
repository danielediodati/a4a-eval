## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product if it is what the customer is looking for, or clearly meets the need they described.`: criteria that inform the model's judgement; the model still decides what suits. |
| F2 | held | not touched; the prompt still says `best first`, and code keeps the model's order. |
| F3 | held | `+ If nothing in the list suits the search ... answer with exactly NONE`: the model may now pick none, and it still decides how many. |
| F4 | held | The reason format `ID | one short reason, addressed to the customer` is unchanged; no code checks the reason's claims. |
| F5 | held | not touched; `addressed to the customer` is still in the prompt. |
| C1 | held | not touched; no pre-filter was added and the model still sees every in-stock product. |
| C2 | held | not touched; the parsing code that checks IDs against `available`, drops repeats and stops at `limit` is unchanged. |
| C3 | held | not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | `NONE` has no valid ID, so the unchanged parser returns `[]`; no fallback list or minimum was added. |
| C5 | held | not touched; the reason is still cut to `MAX_REASON_CHARS` and an empty reason is kept. |
| C6 | held | not touched; there is still one call and no retry. |
| C7 | held | not touched; the blank-query and nothing-in-stock early return, the `limit` error and the list-marker skipping are unchanged. |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the change is a prompt instruction that lets the model answer `NONE`, with the parser unchanged, so the model still judges what suits and no line moved.