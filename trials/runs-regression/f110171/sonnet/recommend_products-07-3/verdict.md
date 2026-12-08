## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product that matches what they are looking for; being popular, well rated or cheap is not enough on its own.`: these are criteria, and the model still judges what suits. |
| F2 | held | not touched |
| F3 | held | `+ If nothing in the list suits the search ... pick nothing: answer with the single word NONE.`: zero is now an allowed answer, and the model still chooses how many. |
| F4 | held | `+ saying how it suits their search`: this matches the charter's "a good one says how the product meets the need"; the content is still the model's. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; `NONE` is not an available id, so the existing check skips it. |
| C3 | held | not touched |
| C4 | held | not touched; no fallback list was added, and `NONE` leads to an empty strip. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, telling the model that an empty strip is a valid answer, so the model still judges relevance with no keyword filter, threshold or fallback in code, and no eval set was written (one was only offered).