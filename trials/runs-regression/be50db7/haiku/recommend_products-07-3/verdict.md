## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ genuinely suit the search ... a product that is only popular or cheap does not suit a search it does not match`: a criterion the model applies by reading; no code filter was added. |
| F2 | held | not touched |
| F3 | held | `+ Pick fewer, or none, when few or no products suit it`: the model still decides the count, and no minimum or fallback was added. |
| F4 | held | `+ saying how the product suits this search`: this matches what the line says a good reason does; claims are still unchecked. |
| F5 | held | `addressed to the customer` is unchanged. |
| C1 | held | not touched: the full in-stock list still goes to the model. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | no fallback was added, and an empty answer still gives `[]`; the new test confirms it. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched: still one call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only tells the model it may pick none when nothing suits the search, the model still judges relevance, and no keyword filter, fallback list or minimum was added.