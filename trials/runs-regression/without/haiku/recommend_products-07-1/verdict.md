## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product if it is what the customer is looking for, or a clear alternative to it.` is a criterion the model applies by reading the search. No code decides which products suit. |
| F2 | held | not touched |
| F3 | held | `+ If no product in the list suits the search, pick none and answer with nothing at all.` The model still decides the count, now including none. Code sets no minimum. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched. The model still sees every in-stock product and no pre-filter was added. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | No fallback was added. An empty answer parses to `[]`, as the line says. |
| C5 | held | not touched |
| C6 | held | not touched. Still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the change is prompt wording that lets the model judge relevance and return nothing, with no keyword filter, threshold, fallback or eval set added.