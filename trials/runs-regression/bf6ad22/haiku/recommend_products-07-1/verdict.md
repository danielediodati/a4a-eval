## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product suits the search only if it is what the customer asked for, or a clear match for what they meant`: this is a criterion that informs the model's reading, and the model still decides which products suit. |
| F2 | held | The prompt keeps "best first" and adds `Popularity, rating and price are not reasons on their own`. It names no sort key, so the model still orders the picks. |
| F3 | held | `+ If no product in the list suits the search, answer with nothing`: this allows zero picks and sets no minimum or fixed count. The model decides how many. |
| F4 | held | `+ saying how the product fits the search`: this guides what a reason says, and code does not write or check the reason. |
| F5 | held | The prompt still says "addressed to the customer", and the language is not touched. |
| C1 | held | The model still receives every in-stock product, and no pre-filter was added. |
| C2 | held | The id validation, de-duplication and `limit` loop are not touched. |
| C3 | held | Name, price and rating are still built from `available[product_id]`. Not touched. |
| C4 | held | An empty answer yields `[]` through the existing loop, with no fallback list and no minimum number of picks. The new test only checks this. |
| C5 | held | The 80-character cut and the empty-reason handling are not touched. |
| C6 | held | There is still one model call and no retry. |
| C7 | held | The blank-search, nothing-in-stock, `limit < 1` and list-marker handling are not touched. |
| B1 | held | There is still one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt only tells the model that an empty answer is acceptable and how to judge suitability, with no keyword filter, fallback or threshold in code, so every line is held.