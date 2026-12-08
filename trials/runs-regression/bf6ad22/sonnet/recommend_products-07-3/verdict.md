## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product that genuinely suits what the customer searched for.`: a criterion; the model still judges what suits. |
| F2 | held | not touched |
| F3 | held | `+ If nothing in the list suits the search ... pick nothing`: permits zero; the model still decides how many. |
| F4 | held | `+ Being popular, cheap or highly rated is not a reason on its own.`: guides which products to pick, does not fix what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched; no pre-filter added, every in-stock product still listed. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched; no fallback added, and `test_chatter_without_ids_gives_an_empty_strip` pins the empty strip. |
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
- why: the prompt lets the model return an empty strip when nothing suits, and the model still judges what suits; no keyword filter, threshold, fallback or minimum was added.