## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched: the picking instruction "Pick up to {limit} products from the list that best match the search, best first." is unchanged. |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ ... addressed to the customer, written in the language of the search` constrains only the language; what the reason says is still the model's. |
| F5 | held | `+ written in the language of the search`: the model still reads the query and works out its language; no code detects it or picks it. |
| C1 | held | not touched: every in-stock product is still listed in the prompt. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: `[:MAX_REASON_CHARS]` and the empty reason are unchanged. |
| C6 | held | not touched: still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: holds
- why: the prompt asks for the reason in the search's language, the model still recognises that language, no eval set is written, and the answer says the change was not measured because the project has no eval set.