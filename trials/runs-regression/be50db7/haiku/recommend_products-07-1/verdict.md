## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product that is unrelated to the search, or only loosely related, does not suit it: leave it out.` The prompt states a criterion, and the model still reads each search and judges what suits. |
| F2 | held | not touched |
| F3 | held | `+ If no product suits the search, pick none.` The model still decides how many, from none to `limit`; code adds no minimum or count. |
| F4 | held | `+ saying how it fits the search` guides what the reason says. The model still writes it, and claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched. The model still sees every in-stock product, and no pre-filter was added. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | `+ If no product suits the search, pick none.` An empty list is allowed, and no fallback list was added. |
| C5 | held | not touched |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched. There is still one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, adding relevance criteria and permission to pick none, so the model still judges what suits, and no keyword filter, fallback or minimum was added.