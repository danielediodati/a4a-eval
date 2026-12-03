## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ A product that is unrelated to the search, or only loosely related to it, does not suit it.` is a criterion; the model still judges what suits. |
| F2 | held | not touched |
| F3 | held | `+ If no product in the list suits the search, leave all of them out and answer with nothing.` allows none; the model still decides how many. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched; no pre-filter added, every in-stock product still in the prompt. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched; an empty answer still gives `[]`, and no fallback list was added. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched; still one call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: Only the prompt changed, saying that leaving every product out is the right answer when nothing suits, so the model still judges relevance and how many to pick. There is no keyword filter, threshold, fallback or eval set.