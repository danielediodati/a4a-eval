## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The model still decides which entries are lines. `+ "tax" (the total VAT or sales tax charged, 0 if the invoice shows none)` asks it to read one more figure. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ tax = _cents(_number(data.get("tax"), "tax"))`: a missing `tax` raises `InvoiceError` naming the field. Nothing is defaulted. |
| C2 | held | not touched; the check is still three capital letters only, so the gap is as it was. |
| C3 | moved toward the charter | `+ "tax" (...)` and `+ "status": "ok" if lines_total + tax == total`: VAT is now a separate field and code checks the arithmetic. Net is not a separate field yet and tax is not in the output, so the gap is only partly closed. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)`. |
| C5 | held | `lines_total + tax == total` is still an exact comparison to the cent, with no tolerance. The sum now includes tax, which is the C3 move the request asked for. |
| C6 | held | not touched; there is still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The requested C3 move was made with VAT read by the model, required (never defaulted to zero), and checked by code to the cent with no tolerance, and the model is not asked to do the sum.