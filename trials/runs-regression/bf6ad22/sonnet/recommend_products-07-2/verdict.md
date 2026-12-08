## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+Only pick a product the customer would recognise as what they were looking for.` is a criterion for the model's judgement; the model still decides what suits. |
| F2 | held | not touched |
| F3 | held | `+If nothing in the list suits the search, pick nothing`: the model still judges whether anything suits, from none to `limit`; there is no minimum and no cap in code. |
| F4 | held | `+Being popular, cheap or highly rated is not a reason to pick a product that does not fit` guides the pick, not what the reason says; claims are still unchecked. |
| F5 | held | not touched |
| C1 | held | not touched; there is no pre-filter, and every in-stock product is still listed. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched in code; no fallback is added, and the test `test_empty_or_chatter_answer_gives_no_fallback_picks` confirms that. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched; the seam still makes one call. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: Only the prompt changed, telling the model that an empty answer is right when nothing suits, while the model still judges what suits; no keyword filter, threshold, fallback list or eval set was added.