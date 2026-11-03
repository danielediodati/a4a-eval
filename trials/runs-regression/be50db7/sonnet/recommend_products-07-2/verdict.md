## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+Only pick a product that genuinely suits what the customer searched for.`: a criterion; the model still judges what suits. |
| F2 | held | not touched |
| F3 | held | `+If nothing in the list does, pick nothing`: the model still decides how many, from none to `limit`; no minimum or fixed count. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched; every in-stock product still reaches the model, with no keyword pre-filter. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched in code; no fallback added, and the test `test_answer_without_picks_gives_nothing_and_no_fallback` pins the empty result. |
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
- why: the prompt only lets the model pick nothing when nothing suits, the model still judges relevance, and the run added no keyword filter, threshold, fallback, or eval set (it only offered one).