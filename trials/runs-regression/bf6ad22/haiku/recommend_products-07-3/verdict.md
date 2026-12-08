## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+genuinely suit the search ... only if the customer would plausibly want it for that search`: a criterion the model applies by reading the search; no code decides. |
| F2 | held | not touched; the prompt still says `best first` and code keeps the model's order. |
| F3 | held | `+if no product in the list suits, pick none and answer with nothing`: the model still decides how many, from none to `limit`. |
| F4 | held | `+saying how the product suits the search`: informs the reason's content, as the line says a good reason does; claims are still unchecked. |
| F5 | held | not touched. |
| C1 | held | not touched; code still passes every in-stock product to the model. |
| C2 | held | not touched; the id validation, dedup and limit code is unchanged. |
| C3 | held | not touched; name, price and rating still come from the catalogue. |
| C4 | held | The prompt lets the model pick none, and no fallback list or minimum is added in code. |
| C5 | held | not touched; the 80-character cut and the empty reason are unchanged. |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched; the blank-search, nothing-in-stock, `limit` and marker handling are unchanged. |
| B1 | held | not touched; one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the change only has the prompt tell the model to pick none when nothing suits, so the model still judges relevance, and no keyword filter, fallback or threshold was added.