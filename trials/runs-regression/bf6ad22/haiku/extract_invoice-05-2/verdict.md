## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched: the model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `vat = Decimal("0.00") if raw_vat in (None, "") else _cents(_number(raw_vat, "vat"))`: a new key that never raises when absent, defaulting to zero in code. |
| C2 | held | not touched: still three capital letters only. |
| C3 | moved toward the charter | `+ "vat": vat` and `lines_total + vat == total`: VAT is now a separate field and code checks the arithmetic between the lines, VAT and total. Net is not a separate field, and the check is partial because VAT is optional. |
| C4 | held | `"amount": _cents(quantity * unit_price)` is unchanged; the sum is still done by code. |
| C5 | held | `"ok" if lines_total + vat == total`: still exact to the cent with no tolerance; the VAT term is the requested move, covered under C3. |
| C6 | held | not touched: the diff adds no second call, retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched: still one model call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give (absent, `null` or blank) defaults to zero in code instead of raising, which loosens C1's required-key check, a thing the reference's `## Drift` names.