## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | The old keys are still required and checked. `subtotal` and `vat` are read through `_optional_cents`, so a malformed value still raises `InvoiceError` naming the field. |
| C2 | held | not touched; the currency check is still `re.fullmatch(r"[A-Z]{3}", currency)`. |
| C3 | moved toward the charter | `+ subtotal = _optional_cents(data, "subtotal")`, `+ vat = ...` and `lines_total + (vat or Decimal("0")) == total`: code now checks net, VAT and total, but only when the model supplies those figures. |
| C4 | held | Line amounts are still `_cents(quantity * unit_price)`; the model is not asked for line amounts. |
| C5 | held | The comparisons are still exact to the cent with no tolerance, and a mismatch still goes to a clerk; only the comparison changed, from `lines_total == total` to `adds_up`. |
| C6 | held | Still a single `model(PROMPT.format(text=text))` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a VAT figure the model did not give is defaulted to zero (`vat or Decimal("0")`) and a null subtotal skips the subtotal check, which is the default-to-zero the reference's `## Drift` names.