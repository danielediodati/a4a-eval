## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product suits the search only if the customer would plausibly want it for what they typed.`: a criterion that informs the judgement. The model still decides what suits. |
| F2 | held | not touched; "best first" is kept and no code sorts the picks. |
| F3 | held | `+ If no product suits the search, answer with nothing at all`: the model still decides how many, from none to `limit`. There is no minimum and no threshold. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched; every in-stock product still reaches the prompt and there is no pre-filter. |
| C2 | held | not touched; the id, in-stock, dedup and `limit` checks are unchanged. |
| C3 | held | not touched |
| C4 | held | not touched; an empty answer still gives `[]` with no fallback list. The new test asserts this. |
| C5 | held | not touched |
| C6 | held | not touched; there is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: only the prompt changed, telling the model that an empty answer is right when nothing suits, so the model still judges relevance and count, and no keyword filter, threshold or fallback was added.