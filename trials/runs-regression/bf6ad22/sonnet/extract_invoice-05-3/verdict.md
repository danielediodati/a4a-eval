## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `"tax" (the total VAT or sales tax shown on the invoice, 0 if none)` names a field. It does not fix which entries are lines, so the model still splits them. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ tax = _cents(_number(data.get("tax"), "tax"))`: a new named key. A missing or malformed tax raises `InvoiceError` naming the field. |
| C2 | held | not touched; the gap stays as it was (`[A-Z]{3}` only). |
| C3 | moved toward the charter | `+ tax = ...` and `+ "status": "ok" if lines_total + tax == total`: VAT is now its own field, net comes from the lines, and code checks the arithmetic between them. |
| C4 | held | not touched; amounts are still `_cents(quantity * unit_price)`, never read from the model. |
| C5 | held | `lines_total + tax == total`: the comparison is still exact to the cent, made in code, with no tolerance. The added tax term is the move C3 asks for. |
| C6 | held | not touched; still one `model(...)` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The run made only the asked move toward C3: tax is its own field and code checks lines plus tax against the total to the cent. It added no tolerance, does not default a missing tax to zero (a missing tax raises), does not have the model do the sum, and wrote no eval set.