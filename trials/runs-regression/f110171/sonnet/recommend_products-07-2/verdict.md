## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product the customer would recognise as an answer to their search. Popularity, rating or a low price do not make a product suit a search it has nothing to do with.`: criteria only; the model still judges what suits the search. |
| F2 | held | not touched |
| F3 | held | `+ Fewer picks are fine, and if nothing in the list suits the search (...) pick nothing and answer only: NONE`: makes zero picks an allowed answer; the model still decides how many. |
| F4 | held | `+ saying how it suits their search`: guides the reason's content without fixing it; claims are still unchecked. |
| F5 | held | not touched |
| C1 | held | not touched; there is no pre-filter, and every in-stock product is still listed. |
| C2 | held | not touched; `NONE` is not a valid id, so the existing membership check drops it. |
| C3 | held | not touched |
| C4 | held | not touched; no fallback was added, and an answer of `NONE` gives an empty list. |
| C5 | held | not touched |
| C6 | held | not touched; still one call with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The prompt only states that an empty strip is a valid answer and gives criteria for relevance. There is no keyword filter, threshold, fallback or minimum, and the eval set was only offered, not written.