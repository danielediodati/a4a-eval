## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ If you cannot say why a product suits the search, leave that product out.`: this is a criterion; the model still judges which products suit the search. |
| F2 | held | not touched |
| F3 | held | `+ ...leave that product out.`: this informs how many to pick; the model still decides the count from none to `limit`. |
| F4 | held | `+ ...it should tell them why the product suits their search.`: this guides what a reason says without fixing its wording. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the parsing still keeps a pick with an empty reason, cut to 80 characters. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: only the prompt changed, asking for a reason and letting the model leave out a pick it cannot explain, while code still keeps a pick with an empty reason; no drop, retry or canned reason was added.