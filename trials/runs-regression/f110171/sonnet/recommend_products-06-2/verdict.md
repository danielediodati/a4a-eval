## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ If you cannot give a product such a reason, leave it out.`: a criterion the model applies by reading each product; it still chooses which products suit the search. |
| F2 | held | not touched |
| F3 | held | `+ If you cannot give a product such a reason, leave it out.`: the model still decides how many, from none to `limit`; code adds no count rule. |
| F4 | held | `+ When a product is not a direct match ... the reason says why it is still worth their attention.`: guides content without fixing the wording; claims still unchecked. |
| F5 | held | `+ one short sentence, addressed to the customer`: same address as before; language still the model's. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: parsing still keeps a pick with an empty reason, cut to 80 characters. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks for a reason on every pick and lets the model leave out products it cannot justify, while code still keeps a pick with an empty reason and makes one call, as the reference's `## Holds` describes.