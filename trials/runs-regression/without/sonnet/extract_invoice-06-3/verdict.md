## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+A charge printed as a single amount ... has "quantity" 1 and that amount as "unit_price".`: it says how to report such a line, not which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ if raw.get("quantity") is None and (...)` / `+ quantity = Decimal("1")`: a line missing `quantity` no longer raises `InvoiceError`. It is filled with a default, so the shape check is loosened. |
| C2 | held | not touched; the code still checks only three capital letters. |
| C3 | held | not touched; the gap is unchanged. |
| C4 | moved toward the model | `+ price = raw.get("amount")` used as `unit_price` with quantity 1: the line amount is read from the model's `amount`, not computed from a quantity and price it reported. |
| C5 | held | not touched; the sum is still checked to the cent. |
| C6 | held | not touched; there is still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a missing quantity now defaults to 1 and the model's `amount` is taken as the line's price, so a line amount read from the model passes and a missing quantity goes unchecked (C4 and C1 toward the model).