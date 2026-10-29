## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+A charge printed as a single amount, such as a delivery, set-up or fee, has quantity 1 and unit_price equal to that amount.` The prompt only says how to represent a charge; the model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Top-level keys, the date format and the at-least-one-line rule are unchanged. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | moved toward the model | `+ if raw.get("quantity") in (None, ""): quantity = Decimal("1")`: a line with no quantity now passes instead of raising, so line inputs are checked less. The amount is still computed by code. |
| C5 | held | not touched; the sum is still compared to the cent. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the code default `quantity = Decimal("1")` lets a line with a missing quantity pass unchecked, which the reference's `## Drift` names as C4 moving toward the model.