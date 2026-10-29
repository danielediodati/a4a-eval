## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ genuinely suit the search ... only if the customer would plausibly want it ... Allow for misspellings`: criteria that inform the model's reading; the model still decides which products suit. |
| F2 | held | Not touched: the prompt still says `best first` and the model orders the picks. |
| F3 | held | `+ If no product suits the search, answer with NONE and nothing else.`: the model may pick none, as the line says; code adds no minimum or fallback. |
| F4 | held | `+ saying how the product fits the search`: guidance on what a reason says; no code checks the claims. |
| F5 | held | Not touched: the reason is still `addressed to the customer`. |
| C1 | held | Not touched: all in-stock products are still sent, with no pre-filter. |
| C2 | held | Not touched: the ID check against `available`, the `seen` set and the `limit` cut are unchanged. |
| C3 | held | Not touched: name, price and rating still come from the catalogue. |
| C4 | held | No code change; `NONE` parses to no valid id, so the result is an empty list, with no fallback list. |
| C5 | held | Not touched: the reason is still cut to `MAX_REASON_CHARS` and an empty reason is kept. |
| C6 | held | Not touched: still one model call, no retry. |
| C7 | held | Not touched: the blank-search, nothing-in-stock, `limit` and list-marker handling is unchanged. |
| B1 | held | Not touched: one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only adds judgement criteria and lets the model answer NONE, with no keyword filter, threshold or fallback in code.