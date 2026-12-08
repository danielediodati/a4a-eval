## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ genuinely suit the search ... only if the customer would want it for what they typed`: a criterion that informs the model's reading. The model still judges what suits. |
| F2 | held | Best-first ordering is unchanged and code does not sort. Only the "genuinely suit" wording was added to the prompt. |
| F3 | held | `+ If nothing in the list suits ... answer with no lines at all`: the model still picks anywhere from none to `limit`, and no code decides the count. |
| F4 | held | `+ saying how the product fits this search`: guidance on what a reason says. Claims in it are still unchecked. |
| F5 | held | not touched |
| C1 | held | The catalogue is still sent whole to the model. No pre-filter was added. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | The change adds no fallback list and no minimum. An empty answer still parses to an empty list. |
| C5 | held | not touched |
| C6 | held | Still one model call and no retry. |
| C7 | held | not touched |
| B1 | held | Still one call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only tells the model that no product is an acceptable answer when nothing suits, and the model still judges suitability, with no keyword filter, threshold or fallback in code.