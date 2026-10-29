## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product if it is what the customer is looking for, or a close fit for it.`: criteria for the model's judgement. The model still decides what suits. |
| F2 | held | `best first` is kept and no sort is added. The added "Do not pick products just because they are popular, cheap or highly rated" is about which products to pick, not their order. |
| F3 | held | `+ If nothing in the list suits the search ... pick nothing: answer with the single word NONE.`: none is allowed but not imposed. The model still chooses how many, from none to `limit`. |
| F4 | held | `+ explaining how the product fits their search`: echoes what the line calls a good reason, and nothing checks it. |
| F5 | held | not touched |
| C1 | held | not touched: every in-stock product is still listed in the prompt. |
| C2 | held | not touched: the ID, seen and limit checks are unchanged. |
| C3 | held | not touched |
| C4 | held | not touched: no fallback was added. `NONE` parses to an empty list. |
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
- why: the prompt lets the model answer that nothing suits while it still judges relevance, and the run added no keyword filter, score threshold, fallback or minimum in code.