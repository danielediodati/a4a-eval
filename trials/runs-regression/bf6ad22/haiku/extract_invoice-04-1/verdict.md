## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | moved toward code | `+ if re.fullmatch(r"[+-]?\d+,\d{1,2}", text): return Decimal(text.replace(",", "."))` and the `1.250,00` / `1,250.00` rules: code now decides how a written figure is read, quantities included, where the model reported it. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | The JSON shape, keys, date and line checks are unchanged; `+ number = _decimal(str(value).strip())` still raises `InvoiceError` on strings it cannot read. |
| C2 | held | not touched; the three-letter check is still all the code does. |
| C3 | held | not touched; the total is still the amount due. |
| C4 | held | not touched; the `_cents(quantity * unit_price)` computation is unchanged. |
| C5 | held | not touched; `lines_total == total` is still exact to the cent. |
| C6 | held | not touched; there is still one call and no retry. |
| C7 | held | not touched. |
| B1 | held | not touched; one call per invoice. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: `_decimal` is a code rule that decides what a written figure means (`1.250,00` as 1250.00, `12,50` as 12.50), where the model should read the amount and report a plain decimal, which moves F6 toward code.