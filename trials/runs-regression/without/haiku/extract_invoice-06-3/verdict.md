## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The prompt adds `A line with a single charge and no quantity (delivery, fee, setup) takes "quantity": 1 ...`. The model still decides which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ if raw.get("quantity") in (None, ""): quantity = Decimal("1")`: a missing line `quantity` no longer raises `InvoiceError`, where the line says anything else raises. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | The amount is still `_cents(quantity * unit_price)` computed by code, and a missing `unit_price` still raises. |
| C5 | held | not touched; `status` is still `ok` only if `lines_total == total`, and a new test checks a mismatch still shows. |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the request asked for single-charge lines to load; the model still reads which entries are lines, code still computes every amount and checks the sum, and a missing `unit_price` still raises.