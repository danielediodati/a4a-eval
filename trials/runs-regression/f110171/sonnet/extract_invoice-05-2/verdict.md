## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The model still decides which entries are lines. Taxes are a separate list the model fills: `"taxes" (a list of objects ... one per tax charged on top of the lines, such as VAT ...)`. |
| F5 | held | not touched. Tax amounts go through `_number` with no sign check, so negative amounts are still accepted. |
| F6 | held | not touched |
| F7 | held | not touched. A blank tax description is also allowed: `str(raw.get("description") or "").strip()`. |
| F8 | held | not touched |
| C1 | held | The required shape gains a key, and a missing one raises naming the field: `+ if not isinstance(raw_taxes, list): raise InvoiceError("taxes is missing")`. |
| C2 | held | not touched. The check is still only three capital letters, so the gap is unchanged. |
| C3 | moved toward the charter | `+ "taxes": taxes, "tax_total": tax_total` and `+ "status": "ok" if lines_total + tax_total == total`: tax comes back as its own field, and code checks the sum. The VAT rate is not checked against the amount, so the gap is closed only in part. |
| C4 | held | Line amounts are still `_cents(quantity * unit_price)`. Tax amounts are figures the model reads off the invoice, not arithmetic it is asked to do. |
| C5 | held | The comparison is still exact, to the cent, in code, with no tolerance: `lines_total + tax_total == total`. This is the sum that C3 calls for. |
| C6 | held | not touched. There is still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The run made the asked move in C3. A missing `taxes` key raises an error instead of defaulting to zero, the sum stays exact in code with no tolerance, and no eval set or scoring script was written.