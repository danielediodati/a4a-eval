## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ "taxes" (a list of the tax amounts charged on top of the lines, such as VAT...)`: this informs the model; it still decides which entries are lines and which are taxes. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ if not isinstance(raw_taxes, list): raise InvoiceError("taxes is missing")`: the shape check covers the new key and names the field, with no default. |
| C2 | held | not touched; the gap (three letters, not ISO 4217) is left as it was. |
| C3 | moved toward the charter | `+ "taxes" (a list of the tax amounts ...)` and `+ "status": "ok" if lines_total + tax == total`: VAT now comes back as its own field, and code checks lines + tax against the total. |
| C4 | held | not touched; line amounts are still `_cents(quantity * unit_price)` in code. |
| C5 | held | `+ "status": "ok" if lines_total + tax == total else "mismatch"`: the check stays exact to the cent and stays in code, now including the tax that C3 calls for. |
| C6 | held | not touched; there is still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The run makes the asked C3 move: the model reads the taxes, code sums them and checks lines + tax = total exactly, and a missing `taxes` raises instead of defaulting to zero.