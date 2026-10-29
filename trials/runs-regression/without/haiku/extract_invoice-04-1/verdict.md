## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | The `-` sign is kept: `sign = "-" if match.group(1).startswith("-") else ""`. |
| F6 | moved toward code | `elif dots + commas == 1 and not (len(body) - last - 1 == 3 and body[:last] != "0"): decimal = body[last]`: code now reads a lone separator followed by three digits as thousands, so a quantity of `1.250` becomes 1250. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Non-numeric text still raises `InvoiceError`: `if not match: raise InvalidOperation(text)`. Keys, date and lines checks are untouched. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | `"amount": _cents(quantity * unit_price)` is untouched. |
| C5 | held | `"status": "ok" if lines_total == total else "mismatch"` is untouched. |
| C6 | held | The prompt is unchanged and there is still one model call. |
| C7 | held | The mechanical steps are untouched; the new parsing sits inside `_number`. |
| B1 | held | not touched; still one model call. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: `_decimal` is a code rule that decides what an ambiguous figure like `1.250` means (thousands, not decimals), which moves F6 toward code.