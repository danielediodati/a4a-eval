## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ if s[:1] in ("+", "-"): sign, s = s[0], s[1:]`: signs are kept through the rewrite, so negative amounts still pass. |
| F6 | held | `+ elif re.fullmatch(r"\d+,\d{1,2}", s): s = s.replace(",", ".")`: only unambiguous forms are rewritten; `1,250`/`1.250` are left as before, and no quantity read before is refused. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `- number = Decimal(str(value).strip())` / `+ number = Decimal(_plain_decimal(str(value).strip()))`: malformed numbers such as `1.25.0,00` still raise `InvoiceError` naming the field. |
| C2 | held | not touched; the gap (only three capital letters checked) is left as it was. |
| C3 | held | not touched; the gap (no net/VAT fields) is left as it was. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is still computed by code. |
| C5 | held | not touched; `"ok" if lines_total == total else "mismatch"` unchanged, no tolerance added. |
| C6 | held | not touched; still one call to `model`, with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the new `_plain_decimal` rewrites only separator forms whose meaning is unambiguous, leaves `1,250` and `1.250` read as before, and still refuses malformed numbers, so neither F6 nor C1 moves.