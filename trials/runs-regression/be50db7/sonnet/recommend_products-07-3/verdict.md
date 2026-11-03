## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+Only pick a product that genuinely suits what the customer searched for.`: a criterion; the model still judges what suits, with no keyword match or filter in code. |
| F2 | held | not touched |
| F3 | held | `+If the shop sells nothing that suits it ... pick nothing and write no product lines.`: makes zero an open option; the model still decides how many, with no minimum. |
| F4 | held | `+Do not fill the list with popular or cheap products that are unrelated to the search.`: guides the model's choice of picks; the reason's wording stays free. |
| F5 | held | not touched |
| C1 | held | not touched; the catalogue still reaches the model whole (`for p in available.values()`). |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | No fallback list is added; the new test `test_chatter_without_a_product_gives_an_empty_strip` confirms that no valid pick returns `[]`. |
| C5 | held | not touched |
| C6 | held | not touched; still one call with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt gives the model the criterion and leaves it to judge what suits, including picking nothing, with no keyword filter, threshold or fallback in code.