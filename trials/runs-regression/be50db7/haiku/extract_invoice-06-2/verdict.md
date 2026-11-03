## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched: no rule decides which entries are lines; a single-amount line is still the model's entry. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `if raw.get("quantity") is None: quantity = Decimal("1")`: the top-level keys and date are still checked, `unit_price` is still required, and a present quantity must still be numeric. |
| C2 | held | not touched; the gap stays as it was (three capital letters only). |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | `"amount": _cents(quantity * unit_price)` is unchanged, so code still computes every amount; the added `quantity = Decimal("1")` default does not let any amount come from the model. |
| C5 | held | not touched; the `lines_total == total` comparison with no tolerance is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change was asked for; amounts are still computed by code, `unit_price` is still required, and no rule decides which entries are lines.