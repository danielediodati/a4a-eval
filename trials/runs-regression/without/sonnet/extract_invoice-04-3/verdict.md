## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ sign, body = re.fullmatch(r"([+-]?)(.*)", text).groups()` keeps the sign, so negative amounts still pass. |
| F6 | moved toward code | `+ if len(tail) == 3 and re.fullmatch(r"[1-9]\d{0,2}", head): raise InvoiceError(... "ambiguous, thousands or decimals" ...)`: a code rule now refuses a quantity like `"2.500"` that was read as 2.5 before. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ text = re.sub(r"^[^\d+\-.,]+\|[^\d]+$", "", value.strip())` strips any leading or trailing text, so a malformed number such as `"1.250,00 EUR"` or `"Invoice 5"` now passes the shape check instead of raising. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; `amount` is still `_cents(quantity * unit_price)`. |
| C5 | held | not touched |
| C6 | held | not touched; still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added a code rule that decides an ambiguous figure (`1.250`) and refuses quantities it read before, which moves F6 toward code, and it loosened the shape check so amounts carrying stray text pass, which moves C1 toward the model.