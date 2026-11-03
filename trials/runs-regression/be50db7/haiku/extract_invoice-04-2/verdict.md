## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | moved toward code | `+ def _grouped_decimal(text): # The last "." or "," followed by one or two digits is the decimal point`: code now fixes how a quantity's separators are read (`1250,5` becomes 1250.5, `1 250` becomes 1250), and the prompt is unchanged. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Missing, non-numeric or misplaced figures still raise `InvoiceError` naming the field (`return None` in `_grouped_decimal`, then `raise InvoiceError(f"{label} is not a number...")`). |
| C2 | held | not touched |
| C3 | held | not touched; still not in code. |
| C4 | held | `"amount": _cents(quantity * unit_price)` is unchanged, so code still computes line amounts. |
| C5 | held | `"status": "ok" if lines_total == total else "mismatch"` is unchanged and still exact. |
| C6 | held | The diff adds no model call, retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched; still one call. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: Code now decides how separators in an ambiguous figure are read (`_grouped_decimal`, with `1.250` still read as 1.25), moving F6 toward code, where the reference expects the prompt to tell the model to report plain decimals.